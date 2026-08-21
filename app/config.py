import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    def __init__(self):
        self.app_name = os.getenv("APP_NAME", "AI Chat Assistant")
        self.environment = os.getenv("ENVIRONMENT", "development")

        self.anthropic_api_key = os.getenv("ANTHROPIC_API_KEY", "")
        self.llm_model = os.getenv("LLM_MODEL", "claude-sonnet-5")
        self.llm_max_tokens = int(os.getenv("LLM_MAX_TOKENS", "1024"))

        self.max_history_messages = int(os.getenv("MAX_HISTORY_MESSAGES", "20"))
        self.max_message_length = int(os.getenv("MAX_MESSAGE_LENGTH", "4000"))

        cors_origins = os.getenv("CORS_ORIGINS", "*")
        self.cors_origins = [o.strip() for o in cors_origins.split(",")]


settings = Settings()
