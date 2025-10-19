"""Configuration Settings"""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"

DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# Database
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{DATA_DIR}/items_database.db")

# Speech Recognition
STT_ENGINE = os.getenv("STT_ENGINE", "google")
STT_LANGUAGE = os.getenv("STT_LANGUAGE", "en-IN")

# Text-to-Speech
TTS_ENGINE = os.getenv("TTS_ENGINE", "pyttsx3")
TTS_RATE = int(os.getenv("TTS_RATE", "150"))

# Wake Word
WAKE_WORD = os.getenv("WAKE_WORD", "chhotu")
WAKE_WORD_THRESHOLD = float(os.getenv("WAKE_WORD_THRESHOLD", "0.5"))

# API
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = LOGS_DIR / "app.log"

# App
APP_MODE = os.getenv("APP_MODE", "development")
DEBUG = os.getenv("DEBUG", "True").lower() == "true"

# Picovoice Porcupine
PICOVOICE_ACCESS_KEY = os.getenv("PICOVOICE_ACCESS_KEY", "Z69F1LSQbbjhrQJNSL/b0ODoggnHZrFk7ylgsmdvuw3aNPxZp9MhHA==")

