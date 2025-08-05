from app.rag import build_vector_store, get_retriever
from app.llm import load_gemma_model
from app.web_search import web_search
from app.cloud import log_interaction
from app.user import get_current_user
import config

index = build_vector_store("./docs")
retriever = get_retriever(index)
model, processor = load_gemma_model()


def format_as_chat(question, context):
    return [
        {
            "role": "system",
            "content": [{"type": "text", "text": "You are a helpful assistant."}],
        },
        {
            "role": "user",
            "content": [{"type": "text", "text": f"{context}\n\nQuestion: {question}"}],
        },
    ]


def get_answer(question: str):
    user = get_current_user()
    docs = retriever.get_relevant_documents(question)
    context = "\n".join([doc.page_content for doc in docs])
    source = docs[0].metadata.get("source") if docs else None
    score = 1.0 if docs else 0.0
    if docs and score >= getattr(config, "RAG_CONFIDENCE_THRESHOLD", 0.7):
        response = f"{docs[0].page_content}\n\n(From {source})"
        log_interaction(user, question, response, source)
        return response, [source]
    else:
        web = web_search(question)
        snippet_str = "\n".join(
            [f"{i+1}. {t} – {u}" for i, (t, u, _) in enumerate(web)]
        )
        fallback_prompt = (
            f"Use these web results to answer:\n{snippet_str}\nQuestion: {question}"
        )
        messages = format_as_chat(fallback_prompt, context)
        inputs = processor.apply_chat_template(
            messages,
            add_generation_prompt=True,
            tokenize=True,
            return_dict=True,
            return_tensors="pt",
        ).to(model.device)
        input_len = inputs["input_ids"].shape[-1]
        import torch

        with torch.inference_mode():
            generation = model.generate(**inputs, max_new_tokens=200, do_sample=False)
            generation = generation[0][input_len:]
        decoded = processor.decode(generation, skip_special_tokens=True)
        response = decoded
        sources = [u for _, u, _ in web]
        log_interaction(user, question, response, sources)
        return response, sources
