import os

class Settings:
    PROJECT_NAME = "AutoPilot AI Agent"
    VERSION = "1.0"

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your_key_here")

settings = Settings()