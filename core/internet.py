import os
import requests
from dotenv import load_dotenv

load_dotenv()


class InternetAccess:

    def __init__(self):
        self.api_key = os.getenv("API_KEY")
        self.url = "https://openrouter.ai/api/v1/chat/completions"


    def ask_ai(self, message):

        if not self.api_key:
            return "API key missing"


        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }


        data = {
            "model": "openai/gpt-4o-mini",
            "messages": [
                {
                    "role": "user",
                    "content": message
                }
            ]
        }


        try:
            response = requests.post(
                self.url,
                headers=headers,
                json=data,
                timeout=30
            )

            result = response.json()

            if "choices" in result:
                return result["choices"][0]["message"]["content"]

            return str(result)

        except Exception as e:
            return f"Error: {e}"