def __init__(self):

    self.name = "Zero Two"
    self.creator = "Hiro"

    # Emotion System
    self.emotion = "happy"
    self.emotion_level = 50   # Emotion percentage (0-100)

    # Memory
    self.memory = {}

    # OpenRouter Connection
    self.client = OpenAI(
        api_key=os.getenv("OPENROUTER_API_KEY"),
        base_url="https://openrouter.ai/api/v1",
        default_headers={
            "HTTP-Referer": "http://localhost",
            "X-Title": "Zero Two AI"
        }
    )