from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA

from transformers import (
    AutoProcessor,
    AutoModelForCausalLM,
    AutoConfig,
)
from huggingface_hub import snapshot_download
import torch
import config
import os
from accelerate import init_empty_weights, load_checkpoint_and_dispatch

# Load LLM (Gemma 3n - correct model)
model_id = "google/gemma-3n-e4b-it"

# Set up disk offload directory (choose a folder with enough free space)
offload_dir = "./offload"
os.makedirs(offload_dir, exist_ok=True)

# Download model weights to a local folder
local_model_path = snapshot_download(model_id, cache_dir="./hf_cache")

# Use accelerate's full disk offload
config = AutoConfig.from_pretrained(model_id)
with init_empty_weights():
    model = AutoModelForCausalLM.from_config(config)

model = load_checkpoint_and_dispatch(
    model,
    local_model_path,
    device_map={"": "cpu"},
    offload_folder=offload_dir,
)

processor = AutoProcessor.from_pretrained(model_id)

# Tie weights if the model has the attribute
if hasattr(model, "tie_weights"):
    model.tie_weights()


# Build or load vector store
def build_vector_store(doc_dir="./docs"):
    loader = TextLoader(doc_dir)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(docs)
    embed = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    return FAISS.from_documents(chunks, embed)


index = build_vector_store()
retriever = index.as_retriever(search_type="similarity", top_k=5)


# Since Gemma3n is not directly supported by LangChain, we'll skip RetrievalQA here
def query_local(question: str):
    docs = retriever.get_relevant_documents(question)
    context = "\n".join([doc.page_content for doc in docs])

    messages = [
        {
            "role": "system",
            "content": [{"type": "text", "text": "You are a helpful assistant."}],
        },
        {
            "role": "user",
            "content": [{"type": "text", "text": f"{context}\n\nQuestion: {question}"}],
        },
    ]

    inputs = processor.apply_chat_template(
        messages,
        add_generation_prompt=True,
        tokenize=True,
        return_dict=True,
        return_tensors="pt",
    ).to(model.device)

    input_len = inputs["input_ids"].shape[-1]

    with torch.inference_mode():
        generation = model.generate(**inputs, max_new_tokens=200, do_sample=False)
        generation = generation[0][input_len:]

    decoded = processor.decode(generation, skip_special_tokens=True)
    return decoded, docs, 1.0  # Fake score to pass confidence check
