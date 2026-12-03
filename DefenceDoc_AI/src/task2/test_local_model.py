
from pathlib import Path
from llama_cpp import Llama

MODEL_PATH = Path("models/qwen2.5-1.5b-instruct-q4_k_m.gguf")

if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

print("Loading local model...")

llm = Llama(
    model_path=str(MODEL_PATH),
    n_ctx=2048,
    n_threads=4,
    n_gpu_layers=0,
    verbose=False
)

response = llm.create_chat_completion(
    messages=[
        {
            "role": "system",
            "content": "You are a precise assistant. Answer only using the given information."
        },
        {
            "role": "user",
            "content": "Summarise in one sentence: The Defence Procurement Manual defines the responsibilities of the Competent Financial Authority."
        }
    ],
    max_tokens=100,
    temperature=0.1
)

print("\nMODEL RESPONSE:")
print(response["choices"][0]["message"]["content"])
