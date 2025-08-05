from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import os


def build_vector_store(doc_dir="./docs"):
    docs = []
    for fname in os.listdir(doc_dir):
        if fname.endswith(".txt"):
            loader = TextLoader(os.path.join(doc_dir, fname))
            docs.extend(loader.load())
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(docs)
    embed = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    return FAISS.from_documents(chunks, embed)


def get_retriever(index, top_k=5):
    return index.as_retriever(search_type="similarity", top_k=top_k)
