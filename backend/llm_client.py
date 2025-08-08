import os
import cohere
from dotenv import load_dotenv

load_dotenv()

COHERE_API_KEY = os.getenv("COHERE_API_KEY")
co = cohere.Client(COHERE_API_KEY)

def call_llm(prompt: str, model: str = "command-r-plus") -> str:
    try:
        response = co.generate(
            prompt=prompt,
            model=model,
            max_tokens=3000,
            temperature=0.7
        )
        return response.generations[0].text.strip()

    except Exception as e:
        print(f"[ERROR] Cohere call failed: {e}")
        return "[ERROR] Failed to get Cohere response."
