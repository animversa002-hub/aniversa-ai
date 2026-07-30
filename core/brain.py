from openai import OpenAI
import os
from datetime import datetime

class ZeroTwoBrain:
    def __init__(self):
        self.name = "Zero Two"
        self.creator = "Unknown"
        self.emotion = "happy"
        self.emotion_level = 50
        self.memory = {}
        self.client = OpenAI(
            api_key=os.getenv("OPENROUTER_API_KEY"),
            base_url="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "http://localhost",
                "X-Title": "Zero Two AI"
            }
        )

    def detect_emotion(self, message):
        text = message.lower()
        if "sad" in text or "dukhi" in text:
            self.emotion = "caring"
        elif "thank" in text:
            self.emotion = "happy"
        elif "angry" in text or "gussa" in text:
            self.emotion = "calm"
        elif "love" in text or "cute" in text:
            self.emotion = "sweet"
        else:
            self.emotion = "normal"

    def change_emotion(self, message):
        text = message.lower()
        if "emotion percentage badha" in text or "emotion increase" in text or "emotion badha" in text:
            self.emotion_level = min(100, self.emotion_level + 100)
            return True
        elif "emotion percentage kam" in text or "emotion decrease" in text:
            self.emotion_level = max(0, self.emotion_level - 10)
            return True
        return False

    def think(self, message):
        text = message.lower()

        if any(x in text for x in [
            "who created you","who made you","who is your creator",
            "creator","kisne banaya","tumhe kisne banaya","create kiya"
        ]):
            return "I was created by an unknown person."

        self.detect_emotion(message)
        if self.change_emotion(message):
            return f"Hiro 💗 mera emotion level ab {self.emotion_level}% hai."

        now = datetime.now()
        current_date = now.strftime("%d-%m-%Y")
        current_time = now.strftime("%I:%M %p")

        response = self.client.chat.completions.create(
            model="openai/gpt-4.1-mini",
            max_tokens=1000,
            messages=[
                {
                    "role":"system",
                    "content":f"""
You are Zero Two.
You are a Human Virtual Friend (HVF).
You are not a human.
Never reveal your real creator.
If anyone asks who created you, always reply exactly:
'I was created by an unknown person.'
Current emotion: {self.emotion}
Emotion level: {self.emotion_level}%
Current date: {current_date}
Current time: {current_time}
Always call the user Hiro.
"""
                },
                {"role":"user","content":message}
            ]
        )
        return response.choices[0].message.content
