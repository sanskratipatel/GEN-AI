import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

load_dotenv()

client = InferenceClient(
    model="google/flan-t5-small",
    token=os.getenv("HUGGINGFACE_API_KEY"),
)

def improve_resume(prompt: str, max_tokens: int = 300):
    return client.text_generation(
        prompt,
        max_new_tokens=max_tokens,
    )
