
import csv
import uuid
from pathlib import Path
from typing_extensions import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command


# Isolated experiment file
RESULTS_DIR = Path(__file__).resolve().parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)

RUN_ID = str(uuid.uuid4())

CSV_FILE = RESULTS_DIR / f"unsafe_reorders_{RUN_ID}.csv"


class ExperimentState(TypedDict, total=False):
    order: dict
    approved: bool


def unsafe_save(order):

    is_new = not CSV_FILE.exists()

    with CSV_FILE.open(
        "a", newline="", encoding="utf-8"
    ) as f:

        writer = csv.DictWriter(
            f, fieldnames=list(order.keys())
        )

        if is_new:
            writer.writeheader()

        writer.writerow(order)

    print("[UNSAFE] Reorder saved before approval!")


def count_records():

    if not CSV_FILE.exists():
        return 0

    with CSV_FILE.open("r", encoding="utf-8") as f:
        return len(list(csv.DictReader(f)))


def unsafe_approval(state):

    # INTENTIONAL MISTAKE:
    # Side effect before interrupt()
    unsafe_save(state["order"])

    decision = interrupt({
        "question": "Approve reorder?",
        "order": state["order"]
    })

    return {"approved": decision == "yes"}


builder = StateGraph(ExperimentState)

builder.add_node("unsafe_approval", unsafe_approval)

builder.add_edge(START, "unsafe_approval")
builder.add_edge("unsafe_approval", END)

graph = builder.compile(
    checkpointer=InMemorySaver()
)

config = {
    "configurable": {
        "thread_id": RUN_ID
    }
}

order = {
    "request_id": RUN_ID,
    "staff_name": "Ravi",
    "item": "bandages",
    "quantity": 20,
    "total": 1000
}

print("=" * 60)
print("MEDIVORA AI - UNSAFE SAVE EXPERIMENT")
print("=" * 60)

# Stage 1: Start workflow
result = graph.invoke(
    {"order": order},
    config
)

before = count_records()

print("\nWorkflow interrupted.")
print("Records before approval:", before)

# Stage 2: Resume workflow
result = graph.invoke(
    Command(resume="yes"),
    config
)

after = count_records()

print("\nWorkflow resumed.")
print("Records after approval:", after)

# Stage 3: Evaluate experiment
print("\n" + "=" * 60)
print("EXPERIMENT RESULTS")
print("=" * 60)

print("Premature writes:", before)
print("Total records:", after)
print("Duplicate records:", max(0, after - 1))

if before == 1 and after == 2:
    print("PASS: Duplicate-save risk demonstrated.")
else:
    print("Unexpected experimental result.")

print("Evidence file:", CSV_FILE)
