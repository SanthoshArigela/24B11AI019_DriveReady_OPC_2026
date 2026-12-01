
import csv
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load API key from .env
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    max_retries=3
)

# Synthetic inventory: item and unit price in INR
INVENTORY = {
    "bandages": 50,
    "face masks": 10,
    "gloves": 20,
    "thermometers": 250,
    "cotton rolls": 40
}

# Data storage location
DATA_DIR = Path(__file__).resolve().parent / "data"

FIELDS = [
    "request_id",
    "staff_name",
    "item",
    "quantity",
    "unit_price",
    "total",
    "status"
]


def save_reorder(order: dict) -> bool:
    """Save an approved demo reorder only once."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    path = DATA_DIR / "reorders.csv"

    # Prevent unauthorized saves
    if order.get("status") != "APPROVED":
        raise ValueError("Owner approval required")

    # Prevent duplicate records
    if path.exists():
        with path.open("r", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row["request_id"] == order["request_id"]:
                    return False

    is_new = (
        not path.exists()
        or path.stat().st_size == 0
    )

    # Save approved reorder
    with path.open(
        "a",
        newline="",
        encoding="utf-8"
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=FIELDS
        )

        if is_new:
            writer.writeheader()

        writer.writerow(order)

    return True
