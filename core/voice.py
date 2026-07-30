import asyncio
import edge_tts
import os
import time
import uuid


class VoiceSystem:

    def __init__(self):

        self.voice = "hi-IN-SwaraNeural"



    async def create_voice(self, text):

        file = f"zero_two_{uuid.uuid4().hex}.mp3"


        communicate = edge_tts.Communicate(
            text,
            self.voice
        )


        await communicate.save(
            file
        )


        return file



    def speak(self, text):

        file = asyncio.run(
            self.create_voice(text)
        )


        os.startfile(
            file
        )