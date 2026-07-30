class EmotionSystem:

    def __init__(self):
        self.current_emotion = "neutral"


    def detect(self, message):

        text = message.lower()

        if "thank" in text or "good" in text or "nice" in text:
            self.current_emotion = "happy"

        elif "sad" in text or "dukhi" in text:
            self.current_emotion = "sad"

        elif "gussa" in text or "angry" in text:
            self.current_emotion = "angry"

        else:
            self.current_emotion = "neutral"

        return self.current_emotion