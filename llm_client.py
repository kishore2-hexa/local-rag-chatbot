import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()


class HostedLLMClient:
    def __init__(self, model_name: str):
        self.api_url = "https://router.huggingface.co/v1/chat/completions"
        self.api_key = os.getenv("HF_API_TOKEN")

        if not self.api_key:
            raise RuntimeError("HF_API_TOKEN not found in .env file")

        self.model_name = model_name

    def generate(self, prompt: str) -> str:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": self.model_name,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.2,
            "max_tokens": 150
        }

        for attempt in range(3):
            try:
                response = requests.post(
                    self.api_url,
                    headers=headers,
                    json=payload,
                    timeout=30
                )
                response.raise_for_status()
                result = response.json()
                return result["choices"][0]["message"]["content"].strip()

            except requests.exceptions.Timeout:
                if attempt == 2:
                    raise RuntimeError("LLM request timed out after retries")
                time.sleep(2)

            except requests.exceptions.HTTPError as e:
                if response.status_code in (502, 503, 504):
                    if attempt == 2:
                        raise
                    time.sleep(2)
                else:
                    raise