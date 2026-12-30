"""Model wrapper with retries and safe fallback (F18)."""

import time

from client import client as default_client
from config import GEMINI_MODEL

FALLBACK_MESSAGE = (
    "Sorry, I'm unable to process your request at the moment. "
    "Please try again later."
)


class ModelWrapper:
    """Wraps the GenAI client with bounded retries and a safe fallback."""

    def __init__(
        self,
        client=None,
        max_retries: int = 3,
        retry_delay: float = 1.0,
    ):
        self.client = client or default_client
        self.model = GEMINI_MODEL
        self.max_retries = max_retries
        self.retry_delay = retry_delay

    def generate(self, prompt: str) -> str:
        last_error = None
        for attempt in range(self.max_retries):
            try:
                response = self.client.models.generate_content(
                    model=self.model,
                    contents=prompt,
                )
                return response.text
            except Exception as exc:
                last_error = exc
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay * (attempt + 1))
        return FALLBACK_MESSAGE


model = ModelWrapper()