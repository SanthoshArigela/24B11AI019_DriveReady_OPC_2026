
import uuid
from typing_extensions import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from schemas import ReorderRequest
from tools import llm, INVENTORY, save_reorder


# ==========================================
# 1. SHARED STATE
# ==========================================

class PharmacyState(TypedDict, total=False):

    message: str
    order: dict
    approved: bool
    reply: str


# Structured output using Pydantic
extractor = llm.with_structured_output(
    ReorderRequest
)


# ==========================================
# 2. SALES & SUPPORT AGENT
# ==========================================

def sales(state: PharmacyState) -> dict:

    request = extractor.invoke(
        "Extract the pharmacy reorder request below. "
        "Do not invent missing details. "
        "Do not substitute unknown inventory items. "
        "Only extract explicitly provided information.\n"
        + state["message"]
    )

    request = ReorderRequest.model_validate(request)

    unit_price = INVENTORY[request.item]

    order = {
        **request.model_dump(),
        "request_id": str(uuid.uuid4()),
        "unit_price": unit_price,
        "total": unit_price * request.quantity
    }

    return {
        "order": order,
        "approved": False
    }


# ==========================================
# 3. HUMAN-IN-THE-LOOP APPROVAL
# ==========================================

def owner_approval(state: PharmacyState) -> dict:

    decision = interrupt({
        "question": "Approve this reorder?",
        "order": state["order"]
    })

    approved = (
        str(decision).strip().lower()
        in ("yes", "y")
    )

    return {
        "approved": approved
    }


# ==========================================
# 4. OPERATIONS AGENT
# ==========================================

def operations(state: PharmacyState) -> dict:

    # Safety check
    if state.get("approved") is not True:
        raise PermissionError(
            "Owner approval required"
        )

    order = {
        **state["order"],
        "status": "APPROVED"
    }

    saved = save_reorder(order)

    if not saved:
        return {
            "reply": "Request already recorded."
        }

    return {
        "reply": (
            f"Approved demo reorder recorded: "
            f"{order['quantity']} x {order['item']}. "
            f"Total: INR {order['total']}."
        )
    }


# ==========================================
# 5. REJECTION NODE
# ==========================================

def decline(state: PharmacyState) -> dict:

    return {
        "reply": (
            "Reorder declined by the owner. "
            "No reorder has been saved."
        )
    }


# ==========================================
# 6. CONDITIONAL ROUTING
# ==========================================

def after_approval(state: PharmacyState) -> str:

    if state.get("approved") is True:
        return "operations"

    return "decline"


# ==========================================
# 7. BUILD LANGGRAPH WORKFLOW
# ==========================================

builder = StateGraph(PharmacyState)

# Register nodes
builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

# Connect nodes
builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")

# Route according to owner's decision
builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", END)
builder.add_edge("decline", END)


# ==========================================
# 8. CHECKPOINT AND GRAPH COMPILATION
# ==========================================

checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)
