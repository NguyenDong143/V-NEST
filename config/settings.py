import os
import logging
from dotenv import load_dotenv

load_dotenv()

def configure_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[logging.StreamHandler()]
    )

THEME = {
    "bg": "#0f172a",
    "text": "#e2e8f0",
    "accent": "#38bdf8"
}

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL_NAME = os.getenv("GEMINI_MODEL_NAME", "gemini-1.5-flash")

logging.getLogger("torch").setLevel(logging.ERROR)
