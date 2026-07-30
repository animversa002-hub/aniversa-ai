import os
import time
import subprocess
from datetime import datetime


class SystemControl:

    def __init__(self):
        self.name = "Zero Two System Control"


    # Computer shutdown
    def shutdown(self):
        os.system("shutdown /s /t 5")


    # Computer restart
    def restart(self):
        os.system("shutdown /r /t 5")


    # Cancel shutdown
    def cancel_shutdown(self):
        os.system("shutdown /a")


    # Open application
    def open_app(self, app_name):

        apps = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "paint": "mspaint.exe"
        }

        if app_name.lower() in apps:
            subprocess.Popen(apps[app_name.lower()])
            return f"{app_name} open kar diya"

        return "Ye app mujhe nahi mili"


    # Current time
    def get_time(self):
        return datetime.now().strftime("%I:%M %p")


    # Current date
    def get_date(self):
        return datetime.now().strftime("%d %B %Y")


    # Current date and time
    def get_datetime(self):
        now = datetime.now()
        return now.strftime("%d %B %Y, %I:%M %p")


    # Save text file
    def save_file(self, filename, text):

        with open(filename, "w", encoding="utf-8") as file:
            file.write(text)

        return "File save ho gayi"