import json
import os


class SettingsManager:

    def __init__(self):

        self.file = "data/settings.json"

        self.default_settings = {
            "language": "Hindi",
            "theme": "Cyber Pink",
            "voice": "default",
            "user_name": "Hiro",

            "save_memory": True,
            "search_history": True,

            "logged_in": False
        }

        if not os.path.exists("data"):
            os.makedirs("data")

        if not os.path.exists(self.file):
            self.save(self.default_settings)

    # ------------------------
    # Load Settings
    # ------------------------

    def load(self):

        try:
            with open(self.file, "r", encoding="utf-8") as f:
                return json.load(f)

        except Exception:
            self.save(self.default_settings)
            return self.default_settings

    # ------------------------
    # Save Settings
    # ------------------------

    def save(self, data):

        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    # ------------------------
    # Update Any Setting
    # ------------------------

    def update(self, key, value):

        data = self.load()
        data[key] = value
        self.save(data)

        return f"{key} updated successfully."

    # ------------------------
    # Login / Logout
    # ------------------------

    def login(self):

        self.update("logged_in", True)

    def logout(self):

        self.update("logged_in", False)

    # ------------------------
    # Memory
    # ------------------------

    def memory_on(self):

        self.update("save_memory", True)

    def memory_off(self):

        self.update("save_memory", False)

    # ------------------------
    # Search History
    # ------------------------

    def history_on(self):

        self.update("search_history", True)

    def history_off(self):

        self.update("search_history", False)

    # ------------------------
    # Theme
    # ------------------------

    def set_theme(self, theme):

        self.update("theme", theme)

    # ------------------------
    # Language
    # ------------------------

    def set_language(self, language):

        self.update("language", language)

    # ------------------------
    # Voice
    # ------------------------

    def set_voice(self, voice):

        self.update("voice", voice)

    # ------------------------
    # Username
    # ------------------------

    def set_username(self, username):

        self.update("user_name", username)

    # ------------------------
    # Get One Setting
    # ------------------------

    def get(self, key):

        data = self.load()
        return data.get(key)