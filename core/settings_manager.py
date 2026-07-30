import json
import os


class SettingsManager:

    def __init__(self):

        self.file = "data/settings.json"

        if not os.path.exists("data"):
            os.makedirs("data")

        if not os.path.exists(self.file):
            self.save({
                "language": "Hindi",
                "theme": "Cyber Pink",
                "voice": "default",
                "user_name": "Hiro"
            })


    def save(self, data):

        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)


    def load(self):

        with open(self.file, "r", encoding="utf-8") as f:
            return json.load(f)


    def update(self, key, value):

        data = self.load()
        data[key] = value
        self.save(data)

        return f"{key} set kar diya Hiro"