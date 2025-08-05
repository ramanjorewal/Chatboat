from huggingface_hub import InferenceClient
import traceback
import time
import os
from dotenv import load_dotenv

load_dotenv()

try:
    print("⏳ Loading Gemma-3n pipeline...")
    start = time.time()
    hf_token = os.getenv("HUGGINGFACE_TOKEN")
    client = InferenceClient(model="google/gemma-3n-e4b-it", token=hf_token)
    print(f"✅ Gemma-3n is accessible and loaded! (Loaded in {time.time()-start:.1f}s)")

    # Example question
    prompt = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Explain black holes in simple terms."}
            ],
        }
    ]

    print("⏳ Running inference...")
    response = client.text_generation("Explain black holes in simple terms.")
    print("✅ Inference complete!")
    print(response)
except Exception as e:
    print("❌ An error occurred:")
    traceback.print_exc()
