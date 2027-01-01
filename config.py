"""Application settings loaded from environment variables."""

import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not GOOGLE_API_KEY or GOOGLE_API_KEY == "YOUR_KEY_HERE":
    raise RuntimeError(
        "GOOGLE_API_KEY is missing or still contains a placeholder value. "
        "Set it in your .env file."
    )