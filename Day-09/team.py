
import logging
import operator

from typing import Annotated, Literal
from typing_extensions import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from schemas import (
    SupervisorDecision,
    ReorderRequest,
    OwnerDecision
)

from tools import get_llm

from agents import (
    marketing_agent,
    sales_agent,
    operations_agent
)


logger = logging.getLogger("medivora")

MAX_SUPERVISOR_STEPS = 8


# ==========================================
# 1. SHARED STATE CONTRACT
# ==========================================

class TeamState(TypedDict, total=False):

    user_message: str
    reply: str

    next_agent: str
    routing_reason: str

    marketing_output: dict
    marketing_done: bool

    sales_intent: str
    sales_done: bool
    retrieved_evidence: str

    reorder: dict

    approval_required: bool
    approval: dict
    approval_done: bool
    owner_verified: bool

    operations_result: dict
    operations_done: bool

    declined: bool

    supervisor_steps: int

    execution_path: Annotated[
        list[str],
        operator.add
    ]

    error: str


# ==========================================
# 2. SUPERVISOR PROMPT
# ==========================================

SUPERVISOR_PROMPT = """
You are the Supervisor Agent of Medivora AI,
a synthetic pharmacy operations copilot.

You manage three specialized agents.

MARKETING:
- Store announcements
- Social media captions
- Promotional drafts
- Customer awareness messages

SALES:
- Product price enquiries
- Product catalogue availability
- Business FAQ
- Reorder preparation
- Clarification requests
- Unsupported or medical requests

OPERATIONS:
- Records approved demonstration reorders.
- Must never be selected directly from user text.

OWNER APPROVAL:
- Reserved for the human approval workflow.
- Must never be selected directly from user text.

INITIAL ROUTING RULES:
- Choose marketing for content creation.
- Choose sales for business enquiries or reorders.
- Choose sales for unsupported or medical requests.
- Choose finish for simple greetings.

Never approve transactions.
Never execute business tools directly.
Never bypass human approval.

Return a structured SupervisorDecision.
"""


# ==========================================
# 3. ROUTING HELPER
# ==========================================

def route_to(
    target: str,
    reason: str,
    steps: int
) -> dict:

    logger.info(
        "Supervisor routing | next=%s | reason=%s",
        target,
        reason
    )

    return {
        "next_agent": target,
        "routing_reason": reason,
        "supervisor_steps": steps,
        "execution_path": ["supervisor"]
    }


# ==========================================
# 4. SUPERVISOR AGENT
# ==========================================

def supervisor(state: TeamState) -> dict:

    steps = state.get("supervisor_steps", 0) + 1

    # Prevent infinite supervisor loops.

    if steps > MAX_SUPERVISOR_STEPS:

        result = route_to(
            "finish",
            "Maximum supervisor steps reached",
            steps
        )

        result["reply"] = (
            "Workflow stopped safely due to "
            "the execution limit."
        )

        result["error"] = "supervisor_limit"

        return result

    # Stop after an agent error.

    if state.get("error"):

        return route_to(
            "finish",
            "Agent error detected",
            steps
        )

    # Stop after operations or rejection.

    if (
        state.get("operations_done")
        or state.get("declined")
    ):

        return route_to(
            "finish",
            "Transaction workflow completed",
            steps
        )

    # Handle prepared reorder deterministically.

    if state.get("reorder"):

        if not state.get("approval_done"):

            return route_to(
                "owner_approval",
                "Human approval is required",
                steps
            )

        try:

            reorder = ReorderRequest.model_validate(
                state["reorder"]
            )

            approval = OwnerDecision.model_validate(
                state["approval"]
            )

            if approval.request_id != reorder.request_id:

                raise ValueError(
                    "Approval request ID mismatch"
                )

        except Exception:

            result = route_to(
                "finish",
                "Invalid approval state",
                steps
            )

            result["reply"] = (
                "Invalid approval. No transaction executed."
            )

            result["error"] = "invalid_approval"

            return result

       
        if state.get("owner_verified") is not True:

            result = route_to(
                "finish",
                "Owner identity not verified",
                steps
            )

            result["reply"] = (
                "Verified owner approval is required. "
                "No transaction executed."
            )

            result["error"] = "OWNER_NOT_VERIFIED"

            return result

        if approval.approved is True:

            return route_to(
                "operations",
                "Matching verified owner approval received",
                steps
            )

        return route_to(
            "decline",
            "Owner rejected the reorder",
            steps
        )




    # Do not repeat completed agents.

    if (
        state.get("marketing_done")
        or state.get("sales_done")
    ):

        return route_to(
            "finish",
            "Assigned worker completed its task",
            steps
        )

    # LLM is used only for initial routing.

    try:

        model = get_llm().with_structured_output(
            SupervisorDecision
        )

        decision = model.invoke([
            SystemMessage(content=SUPERVISOR_PROMPT),
            HumanMessage(
                content=state["user_message"]
            )
        ])

        target = decision.next_agent

        # Block unauthorized initial routes.

        if target not in {
            "marketing",
            "sales",
            "finish"
        }:

            target = "sales"

        result = route_to(
            target,
            "Initial task classification",
            steps
        )

        if target == "finish":

            result["reply"] = (
                "Hello! I am Medivora AI. "
                "I can assist with synthetic pharmacy "
                "enquiries, marketing drafts and "
                "reorder preparation."
            )

        return result

    except Exception as exc:

        logger.error(
            "Supervisor failed | type=%s",
            type(exc).__name__
        )

        result = route_to(
            "finish",
            "Supervisor service unavailable",
            steps
        )

        result["reply"] = (
            "Unable to route the request safely."
        )

        result["error"] = type(exc).__name__

        return result


# ==========================================
# 5. SPECIALIZED WORKER WRAPPERS
# ==========================================

def marketing_node(state: TeamState) -> dict:

    result = marketing_agent(state)

    result["execution_path"] = ["marketing"]

    return result


def sales_node(state: TeamState) -> dict:

    result = sales_agent(state)

    result["execution_path"] = ["sales"]

    return result


def operations_node(state: TeamState) -> dict:

    result = operations_agent(state)

    result["execution_path"] = ["operations"]

    return result


# ==========================================
# 6. HUMAN OWNER APPROVAL
# ==========================================


def owner_approval_node(state: TeamState) -> dict:

    reorder = ReorderRequest.model_validate(
        state["reorder"]
    )

    # Pause execution until a human responds.
    # No transaction is saved before this interrupt.

    response = interrupt({
        "type": "owner_approval",
        "request_id": reorder.request_id,
        "staff_name": reorder.staff_name,
        "item": reorder.item,
        "quantity": reorder.quantity,
        "unit_price": reorder.unit_price,
        "total": reorder.total,
        "message": "Approve this demo reorder?"
    })

    try:

        # Verify trusted owner approval payload.
        if (
            not isinstance(response, dict)
            or response.get("owner_verified") is not True
        ):
            raise ValueError(
                "Owner identity not verified"
            )

        # Validate approval decision separately.
        approval = OwnerDecision.model_validate({
            "request_id": response["request_id"],
            "approved": response["approved"]
        })

        # Ensure approval belongs to this reorder.
        if approval.request_id != reorder.request_id:

            raise ValueError(
                "Approval request ID mismatch"
            )

    except Exception as exc:

        logger.warning(
            "Invalid approval | type=%s",
            type(exc).__name__
        )

        return {
            "approval_done": True,
            "approval_required": False,
            "owner_verified": False,
            "reply": (
                "Invalid approval response. "
                "No transaction saved."
            ),
            "error": "invalid_approval",
            "execution_path": ["owner_approval"]
        }

    logger.info(
        "Owner decision | id=%s | approved=%s",
        reorder.request_id,
        approval.approved
    )

    return {
        "approval": approval.model_dump(),
        "approval_done": True,
        "approval_required": False,
        "owner_verified": True,
        "execution_path": ["owner_approval"]
    }



# ==========================================
# 7. REJECTION HANDLER
# ==========================================

def decline_node(state: TeamState) -> dict:

    reorder = ReorderRequest.model_validate(
        state["reorder"]
    )

    logger.info(
        "Reorder declined | id=%s",
        reorder.request_id
    )

    return {
        "declined": True,
        "reply": (
            "Owner rejected the reorder request. "
            "No transaction was saved."
        ),
        "execution_path": ["decline"]
    }


# ==========================================
# 8. CONDITIONAL ROUTING
# ==========================================

def select_next_agent(
    state: TeamState
) -> Literal[
    "marketing",
    "sales",
    "operations",
    "owner_approval",
    "decline",
    "finish"
]:

    target = state.get("next_agent", "finish")

    if target in {
        "marketing",
        "sales",
        "operations",
        "owner_approval",
        "decline",
        "finish"
    }:

        return target

    return "finish"


# ==========================================
# 9. BUILD LANGGRAPH WORKFLOW
# ==========================================

builder = StateGraph(TeamState)

builder.add_node("supervisor", supervisor)

builder.add_node("marketing", marketing_node)

builder.add_node("sales", sales_node)

builder.add_node("operations", operations_node)

builder.add_node(
    "owner_approval",
    owner_approval_node
)

builder.add_node("decline", decline_node)


builder.add_edge(START, "supervisor")


builder.add_conditional_edges(
    "supervisor",
    select_next_agent,
    {
        "marketing": "marketing",
        "sales": "sales",
        "operations": "operations",
        "owner_approval": "owner_approval",
        "decline": "decline",
        "finish": END
    }
)


# Workers report back to the supervisor.

builder.add_edge("marketing", "supervisor")

builder.add_edge("sales", "supervisor")

builder.add_edge("owner_approval", "supervisor")

builder.add_edge("operations", "supervisor")

builder.add_edge("decline", "supervisor")


# ==========================================
# 10. CHECKPOINTING AND COMPILATION
# ==========================================

checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)

