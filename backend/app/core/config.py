"""Configuration settings for the application."""
import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Application settings loaded from environment variables."""
    
    HF_API_TOKEN: str = os.getenv("HF_API_TOKEN", "")
    HF_MODEL_ID: str = os.getenv("HF_MODEL_ID", "")
    
    @property
    def HF_API_URL(self) -> str:
        """Get the Hugging Face API URL based on model ID."""
        if not self.HF_MODEL_ID:
            return ""
        return f"https://api-inference.huggingface.co/models/{self.HF_MODEL_ID}"
    
    API_V1_PREFIX: str = "/api/v1"
    
    REQUEST_TIMEOUT: int = 30


settings = Settings()

