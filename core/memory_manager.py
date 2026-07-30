import json
import os
from datetime import datetime


class MemoryManager:

    def __init__(self):

        self.file = "memory/memory.json"

        folder = os.path.dirname(self.file)

        if not os.path.exists(folder):
            os.makedirs(folder)


        if not os.path.exists(self.file):
            self.create_memory()



    # ==========================
    # Create Permanent Memory
    # ==========================

    def create_memory(self):

        data = {

            "user_name": "Hiro",

            "created_date": datetime.now().strftime(
                "%d-%m-%Y"
            ),

            "last_active": datetime.now().strftime(
                "%d-%m-%Y"
            ),

            "facts": [],

            "conversation": []
        }


        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )



    # ==========================
    # Load Memory
    # ==========================

    def load_memory(self):

        with open(
            self.file,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)


        # Update today's date

        data["last_active"] = datetime.now().strftime(
            "%d-%m-%Y"
        )


        self.update_file(data)


        return data



    # ==========================
    # Save File
    # ==========================

    def update_file(self, data):

        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )



    # ==========================
    # Save Conversation
    # ==========================

    def save_memory(self, text):

        data = self.load_memory()

        data["conversation"].append(
            text
        )

        self.update_file(
            data
        )



    def remember(self, text):

        self.save_memory(
            text
        )



    # ==========================
    # Save Important Facts
    # ==========================

    def save_fact(self, fact):

        data = self.load_memory()


        if fact not in data["facts"]:

            data["facts"].append(
                fact
            )


        self.update_file(
            data
        )



    # ==========================
    # Get All Memory
    # ==========================

    def get_memory(self):

        return self.load_memory()