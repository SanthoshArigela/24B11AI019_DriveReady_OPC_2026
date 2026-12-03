
import os
import csv
import uuid
import hashlib
import logging

from pathlib import Path
from datetime import datetime, timezone
from functools import lru_cache
from threading import Lock

import chromadb

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool

from schemas import (
    ReorderRequest,
    OwnerDecision,
    OperationsResult
)


# ==========================================
# 1. CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"

DATA_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)

load_dotenv(BASE_DIR / ".env")

FACTS_FILE = DATA_DIR / "business_facts.txt"
REORDERS_FILE = DATA_DIR / "reorders.csv"
CHROMA_DIR = DATA_DIR / "chroma"

SAVE_LOCK = Lock()

logging.basicConfig(
    filename=str(RESULTS_DIR / "team.log"),
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger("medivora")


# ==========================================
# 2. GROQ LLM
# ==========================================

@lru_cache(maxsize=1)
def get_llm():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is missing from .env"
        )

    return ChatGroq(
        model="openai/gpt-oss-20b",
        api_key=api_key,
        temperature=0,
        max_retries=2,
        timeout=60
    )


# ==========================================
# 3. SYNTHETIC PRODUCT CATALOGUE
# ==========================================

INVENTORY = {
    "bandages": 50,
    "face masks": 10,
    "thermometers": 250,
    "gloves": 20,
    "cotton rolls": 40,
    "sanitizers": 100
}

ALIASES = {
    "bandage": "bandages",
    "mask": "face masks",
    "masks": "face masks",
    "face mask": "face masks",
    "thermometer": "thermometers",
    "glove": "gloves",
    "cotton roll": "cotton rolls",
    "sanitizer": "sanitizers",
    "sanitizer bottle": "sanitizers",
    "sanitizer bottles": "sanitizers"
}


def normalize_item(item: str) -> str:

    item = " ".join(item.lower().strip().split())

    return ALIASES.get(item, item)


@tool
def get_price(item: str) -> str:
    """Retrieve the synthetic unit price of a supported
    pharmacy product in INR."""

    item = normalize_item(item)

    if item not in INVENTORY:
        return f"Unsupported product: {item}"

    return f"{item}: INR {INVENTORY[item]} per unit."


@tool
def is_available(item: str) -> str:
    """Check whether a product exists in the synthetic
    pharmacy catalogue. Does not verify physical stock."""

    item = normalize_item(item)

    if item in INVENTORY:
        return f"{item} is supported in the demo catalogue."

    return f"{item} is not supported in the demo catalogue."


# ==========================================
# 4. CHROMADB KNOWLEDGE BASE
# ==========================================

@lru_cache(maxsize=1)
def initialize_rag():

    facts = [
        line.strip()
        for line in FACTS_FILE.read_text(
            encoding="utf-8"
        ).splitlines()
        if line.strip()
    ]

    if not facts:
        raise RuntimeError("Knowledge base is empty.")

    fingerprint = hashlib.sha256(
        "\n".join(facts).encode("utf-8")
    ).hexdigest()[:16]

    client = chromadb.PersistentClient(
        path=str(CHROMA_DIR)
    )

    collection = client.get_or_create_collection(
        name=f"medivora_faq_{fingerprint}",
        metadata={"hnsw:space": "cosine"}
    )

    collection.upsert(
        ids=[
            f"fact_{i:03d}"
            for i in range(1, len(facts) + 1)
        ],
        documents=facts
    )

    logger.info(
        "RAG initialized | facts=%s",
        len(facts)
    )

    return collection


@tool
def search_faq(question: str) -> str:
    """Search verified synthetic Medivora AI business facts.
    Use for business policies, hours, approval rules,
    supported services and operational questions."""

    if not question.strip():
        return "Please provide a business question."

    try:

        collection = initialize_rag()

        results = collection.query(
            query_texts=[question],
            n_results=min(3, collection.count()),
            include=["documents", "distances"]
        )

        documents = results["documents"][0]
        distances = results["distances"][0]
        ids = results["ids"][0]

        relevant = [
            f"[{fact_id}] {document}"
            for fact_id, document, distance in zip(
                ids, documents, distances
            )
            if distance <= 0.65
        ]

        if not relevant:
            return (
                "No sufficiently relevant information "
                "was found in the business knowledge base."
            )

        return "\n".join(relevant)

    except Exception as exc:

        logger.error(
            "RAG retrieval failed | type=%s",
            type(exc).__name__
        )

        return "Business knowledge retrieval is unavailable."


# ==========================================
# 5. REORDER PREPARATION
# ==========================================

def prepare_reorder(
    staff_name: str,
    item: str,
    quantity: int
) -> ReorderRequest:

    item = normalize_item(item)

    if not staff_name.strip():
        raise ValueError("Staff name is required.")

    if item not in INVENTORY:
        raise ValueError("Unsupported inventory product.")

    if type(quantity) is not int:
        raise ValueError("Quantity must be an integer.")

    return ReorderRequest(
        request_id=str(uuid.uuid4()),
        staff_name=staff_name.strip(),
        item=item,
        quantity=quantity,
        unit_price=INVENTORY[item]
    )


# ==========================================
# 6. DEMONSTRATION INVOICE
# ==========================================

def generate_invoice(
    reorder: ReorderRequest
) -> str:

    return (
        "MEDIVORA AI - DEMO REORDER INVOICE\n"
        "--------------------------------\n"
        f"Request ID: {reorder.request_id}\n"
        f"Staff: {reorder.staff_name}\n"
        f"Product: {reorder.item}\n"
        f"Quantity: {reorder.quantity}\n"
        f"Unit price: INR {reorder.unit_price}\n"
        f"Total: INR {reorder.total}\n"
        "Status: APPROVED\n"
        "Synthetic demonstration only."
    )


# ==========================================
# 7. SAFE REORDER PERSISTENCE
# ==========================================

def save_reorder(
    reorder: ReorderRequest,
    approval: OwnerDecision
) -> OperationsResult:

    request_id = reorder.request_id

    # Verify approval belongs to this request.
    if approval.request_id != request_id:

        return OperationsResult(
            request_id=request_id,
            status="error",
            message="Approval request ID mismatch."
        )

    # Never save rejected requests.
    if approval.approved is not True:

        logger.warning(
            "Reorder declined | id=%s",
            request_id
        )

        return OperationsResult(
            request_id=request_id,
            status="declined",
            message="Owner approval was not granted."
        )

    # Verify the price against the catalogue.
    if INVENTORY.get(reorder.item) != reorder.unit_price:

        return OperationsResult(
            request_id=request_id,
            status="error",
            message="Invalid product or price."
        )

    try:

        with SAVE_LOCK:

            # Prevent duplicate writes within this process.
            if REORDERS_FILE.exists():

                with REORDERS_FILE.open(
                    "r",
                    encoding="utf-8",
                    newline=""
                ) as file:

                    for row in csv.DictReader(file):

                        if row["request_id"] == request_id:

                            logger.warning(
                                "Duplicate prevented | id=%s",
                                request_id
                            )

                            return OperationsResult(
                                request_id=request_id,
                                status="duplicate",
                                message=(
                                    "Reorder already recorded."
                                )
                            )

            record = {
                "request_id": request_id,
                "staff_name": reorder.staff_name,
                "item": reorder.item,
                "quantity": reorder.quantity,
                "unit_price": reorder.unit_price,
                "total": reorder.total,
                "status": "APPROVED",
                "timestamp": datetime.now(
                    timezone.utc
                ).isoformat()
            }

            write_header = (
                not REORDERS_FILE.exists()
                or REORDERS_FILE.stat().st_size == 0
            )

            with REORDERS_FILE.open(
                "a",
                encoding="utf-8",
                newline=""
            ) as file:

                writer = csv.DictWriter(
                    file,
                    fieldnames=list(record.keys())
                )

                if write_header:
                    writer.writeheader()

                writer.writerow(record)

        logger.info(
            "Approved reorder saved | id=%s | total=%s",
            request_id,
            reorder.total
        )

        return OperationsResult(
            request_id=request_id,
            status="saved",
            message="Approved demo reorder recorded.",
            invoice=generate_invoice(reorder)
        )

    except Exception as exc:

        logger.error(
            "Persistence failed | id=%s | type=%s",
            request_id,
            type(exc).__name__
        )

        return OperationsResult(
            request_id=request_id,
            status="error",
            message="Unable to confirm reorder persistence."
        )


# Tools accessible to Sales & Support Agent.
SALES_TOOLS = [
    get_price,
    is_available,
    search_faq
]
