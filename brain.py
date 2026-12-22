import os
import requests

def ask_local_llm(prompt: str):
    if os.getenv("USE_OLLAMA", "true").lower() != "true":
        return None
    url = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
    model = os.getenv("OLLAMA_MODEL", "qwen2.5:1.5b")
    try:
        response = requests.post(url, json={
            "model": model,
            "prompt": "You are a concise, helpful Mac voice assistant. "
                      "You cannot execute actions. Do not claim to have changed files or settings. "
                      "Answer in English.\nUser: " + prompt,
            "stream": False
        }, timeout=60)
        response.raise_for_status()
        return response.json().get("response", "").strip()
    except requests.RequestException:
        return None
