from fastapi import FastAPI, Form
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os
from fastapi.responses import HTMLResponse

load_dotenv(dotenv_path="../.env")

app = FastAPI(title="Prompt Playground API")
client = InferenceClient(
    model="google/flan-t5-small",
    token=os.getenv("HUGGINGFACE_API_KEY"),
)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <head>
            <title>Prompt Playground</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    background-color: #0f172a;
                    color: #e5e7eb;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                }

                .card {
                    background-color: #1e293b;
                    padding: 30px;
                    border-radius: 10px;
                    width: 500px;
                    box-shadow: 0 10px 25px rgba(0,0,0,0.4);
                }

                h2 {
                    text-align: center;
                    color: #38bdf8;
                }

                label {
                    font-weight: bold;
                }

                textarea, input {
                    width: 100%;
                    padding: 10px;
                    margin-top: 8px;
                    margin-bottom: 16px;
                    border-radius: 5px;
                    border: none;
                    font-size: 14px;
                }

                textarea {
                    height: 100px;
                }

                button {
                    width: 100%;
                    padding: 12px;
                    background-color: #38bdf8;
                    color: #020617;
                    font-size: 16px;
                    border: none;
                    border-radius: 5px;
                    cursor: pointer;
                }

                button:hover {
                    background-color: #0ea5e9;
                }

                footer {
                    text-align: center;
                    margin-top: 10px;
                    font-size: 12px;
                    color: #94a3b8;
                }
            </style>
        </head>

        <body>
            <div class="card">
                <h2>🧠 Prompt Playground</h2>

                <form action="/generate" method="post">
                    <label>Prompt</label>
                    <textarea name="prompt">
What is the capital of India?
                    </textarea>

                    <label>Max Tokens</label>
                    <input type="number" name="max_tokens" value="50" min="10" max="300">

                    <button type="submit">🚀 Generate</button>
                </form>

                <footer>
                    Powered by Hugging Face + FastAPI
                </footer>
            </div>
        </body>
    </html>
    """

@app.post("/generate")
def generate_text(
    prompt: str = Form(...),
    max_tokens: int = Form(50),
): 
    print(f"Received prompt: {prompt} with max_tokens: {max_tokens}")

    response = client.text_generation(
        prompt,
        max_new_tokens=max_tokens,
    )

    return {
        "prompt": prompt,
        "response": response,
        "max_tokens": max_tokens,
    }
