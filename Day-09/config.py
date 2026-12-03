
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env", override=True)


def required_env(name):
    value = os.getenv(name, "").strip()

    if not value:
        raise ValueError(
            f"Missing environment variable: {name}"
        )

    return value


# Groq configuration
GROQ_API_KEY = required_env("GROQ_API_KEY")

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "openai/gpt-oss-20b"
)


# Telegram configuration
TELEGRAM_BOT_TOKEN = required_env(
    "TELEGRAM_BOT_TOKEN"
)

OWNER_CHAT_ID = int(
    required_env("OWNER_CHAT_ID")
)

OWNER_USER_ID = int(
    required_env("OWNER_USER_ID")
)


# Google Sheets configuration
GOOGLE_CREDENTIALS_FILE = BASE_DIR / os.getenv(
    "GOOGLE_CREDENTIALS_FILE",
    "credentials.json"
)

SHEET_ID = required_env("SHEET_ID")

WORKSHEET_NAME = os.getenv(
    "WORKSHEET_NAME",
    "Reorders"
)


# Gmail API configuration
GMAIL_ADDRESS = required_env("GMAIL_ADDRESS")

OWNER_EMAIL = required_env("OWNER_EMAIL")

GMAIL_CREDENTIALS_FILE = BASE_DIR / os.getenv(
    "GMAIL_CREDENTIALS_FILE",
    "gmail_credentials.json"
)

GMAIL_TOKEN_FILE = BASE_DIR / os.getenv(
    "GMAIL_TOKEN_FILE",
    "gmail_token.json"
)

GMAIL_SCOPES = [
    "https://www.googleapis.com/auth/gmail.send"
]


# Application configuration
APP_NAME = "Medivora AI"

DEMO_MODE = True

MAX_SUPERVISOR_STEPS = 10


# Local directories
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"

BUSINESS_FACTS_FILE = (
    DATA_DIR / "business_facts.txt"
)

CHROMA_DIR = DATA_DIR / "chroma"

DATA_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)


def validate_config():

    required_files = [
        GOOGLE_CREDENTIALS_FILE,
        GMAIL_CREDENTIALS_FILE,
        GMAIL_TOKEN_FILE,
        BUSINESS_FACTS_FILE
    ]

    for file in required_files:
        if not file.is_file():
            raise FileNotFoundError(
                f"Required file missing: {file.name}"
            )

    if OWNER_USER_ID <= 0:
        raise ValueError("Invalid owner user ID")

    if not DEMO_MODE:
        raise ValueError("Demo mode must remain enabled")

    print("Medivora AI configuration validated successfully!")


if __name__ == "__main__":
    validate_config()
