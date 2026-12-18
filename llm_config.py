import os
import json
import time
import urllib.request
import urllib.error
from dotenv import load_dotenv

load_dotenv()

class SimpleGeminiLLM:
    def __init__(self, models=("gemini-2.5-flash", "gemini-2.5-flash-lite")):
        raw_key = os.getenv("GOOGLE_API_KEY", "")
        self.api_key = raw_key.strip().strip('"').strip("'")
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY not found in .env file.")
        self.models = models

    def invoke(self, prompt: str, max_retries: int = 4):
        payload = json.dumps({
            "contents": [{"parts": [{"text": prompt}]}]
        }).encode("utf-8")

        last_error = None
        for model in self.models:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={self.api_key}"
            for attempt in range(1, max_retries + 1):
                req = urllib.request.Request(
                    url,
                    data=payload,
                    headers={"Content-Type": "application/json"},
                    method="POST"
                )
                try:
                    with urllib.request.urlopen(req) as resp:
                        data = json.loads(resp.read().decode("utf-8"))
                    text = data["candidates"][0]["content"]["parts"][0]["text"]
                    return type("Response", (), {"content": text})()
                except urllib.error.HTTPError as e:
                    error_body = e.read().decode("utf-8", errors="ignore")
                    last_error = f"Gemini API Error ({e.code}) on {model}: {error_body}"
                    if e.code in (429, 503):
                        wait = attempt * 3
                        print(f"   [Server busy ({e.code}) on {model}, retrying in {wait}s...]")
                        time.sleep(wait)
                    else:
                        raise RuntimeError(last_error) from e

        raise RuntimeError(last_error)

def get_llm():
    return SimpleGeminiLLM()
