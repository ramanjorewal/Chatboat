from rag import query_local
from web_search import web_search
from aws_logging import log_interaction
import config
from transformers import pipeline
import os
from dotenv import load_dotenv
import torch

# Load token from .env file
load_dotenv()
hf_token = os.environ.get("HF_TOKEN")

if not hf_token:
    raise ValueError(
        "❌ Hugging Face token (HF_TOKEN) not found in environment. Please check your .env file."
    )

# Load fallback generation pipeline (Gemma 3n)
generation_pipeline = pipeline(
    "image-text-to-text",  # Gemma uses image-text-to-text pipeline
    model="google/gemma-3n-e4b-it",
    token=hf_token,
    device="cuda" if torch.cuda.is_available() else "cpu",
    torch_dtype=torch.float32,  # Use torch.bfloat16 if your GPU supports it
)


# Step 4: Format as chat messages for instruction-tuned generation
def format_as_chat(question):
    return [
        {
            "role": "system",
            "content": [{"type": "text", "text": "You are a helpful assistant."}],
        },
        {"role": "user", "content": [{"type": "text", "text": question}]},
    ]


def get_answer(question: str, user_id: str = "anonymous"):
    ans, docs, score = query_local(question)
    sources = []

    if ans and score >= config.RAG_CONFIDENCE_THRESHOLD:
        sources = [d.metadata.get("source") for d in docs]
        response = f"{ans}\n\n(From {sources[0]})"
    else:
        web = web_search(question)
        snippet_str = "\n".join(
            [f"{i+1}. {t} – {u}" for i, (t, u, _) in enumerate(web)]
        )
        fallback_prompt = (
            f"Use these web results to answer:\n{snippet_str}\nQuestion: {question}"
        )

        messages = format_as_chat(fallback_prompt)

        result = generation_pipeline(text=messages, max_new_tokens=512)
        response = result[0]["generated_text"][-1]["content"]
        sources = [u for _, u, _ in web]

    log_interaction(user_id, question, response, sources)
    return response, sources
