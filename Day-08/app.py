
import uuid
import logging
import time

from langgraph.types import Command

from team import graph


logger = logging.getLogger("medivora")


# ==========================================
# 1. APPLICATION HEADER
# ==========================================

def show_header():

    print("=" * 65)
    print("MEDIVORA AI - PHARMACY OPERATIONS COPILOT")
    print("Day 08 - AI Workforce with a Supervisor")
    print("Synthetic educational demonstration only")
    print("=" * 65)

    print("\nAvailable services:")
    print("1. Marketing drafts")
    print("2. Product price enquiries")
    print("3. Product catalogue availability")
    print("4. Business FAQ")
    print("5. Reorder preparation")
    print("6. Owner-approved demo transactions")

    print("\nType 'quit' to exit.")
    print("=" * 65)


# ==========================================
# 2. HUMAN OWNER APPROVAL
# ==========================================

def request_owner_approval(payload: dict):

    print("\n" + "-" * 65)
    print("OWNER APPROVAL REQUIRED")
    print("-" * 65)

    print(f"Request ID : {payload['request_id']}")
    print(f"Staff      : {payload['staff_name']}")
    print(f"Product    : {payload['item']}")
    print(f"Quantity   : {payload['quantity']}")
    print(f"Unit price : INR {payload['unit_price']}")
    print(f"Total      : INR {payload['total']}")

    print("-" * 65)
    print("Simulated owner approval - demo only.")

    while True:

        decision = input(
            "Approve reorder? (yes/no): "
        ).strip().lower()

        if decision in {"yes", "y"}:

            approved = True
            break

        if decision in {"no", "n"}:

            approved = False
            break

        print("Invalid input. Enter yes or no.")

    return {
        "request_id": payload["request_id"],
        "approved": approved
    }


# ==========================================
# 3. DISPLAY WORKFLOW RESULTS
# ==========================================

def display_result(result: dict, elapsed: float):

    print("\n" + "=" * 65)
    print("MEDIVORA AI RESPONSE")
    print("=" * 65)

    print(
        result.get(
            "reply",
            "No response was generated."
        )
    )

    path = result.get("execution_path", [])

    print("\n" + "-" * 65)
    print("WORKFLOW EXECUTION DETAILS")
    print("-" * 65)

    print(
        "Execution path:",
        " -> ".join(path)
    )

    print(
        "Supervisor decisions:",
        result.get("supervisor_steps", 0)
    )

    print(
        "Execution time:",
        f"{elapsed:.2f} seconds"
    )

    if result.get("operations_result"):

        operation = result["operations_result"]

        print(
            "Transaction status:",
            operation.get("status", "unknown")
        )

    if result.get("declined"):

        print("Transaction status: DECLINED")

    if result.get("error"):

        print("Workflow error:", result["error"])

    print("=" * 65)


# ==========================================
# 4. EXECUTE WORKFORCE
# ==========================================

def run_workforce(user_message: str):

    thread_id = str(uuid.uuid4())

    config = {
        "configurable": {
            "thread_id": thread_id
        },
        "recursion_limit": 25
    }

    initial_state = {
        "user_message": user_message,
        "supervisor_steps": 0,
        "execution_path": [],
        "marketing_done": False,
        "sales_done": False,
        "approval_done": False,
        "approval_required": False,
        "operations_done": False,
        "declined": False
    }

    logger.info(
        "Workflow started | thread=%s",
        thread_id
    )

    start = time.perf_counter()

    result = graph.invoke(
        initial_state,
        config=config
    )

    # --------------------------------------
    # Handle human-in-the-loop interruption
    # --------------------------------------

    interrupts = result.get("__interrupt__", ())

    if interrupts:

        if len(interrupts) != 1:

            raise RuntimeError(
                "Unexpected number of approval requests."
            )

        payload = interrupts[0].value

        if payload.get("type") != "owner_approval":

            raise RuntimeError(
                "Unexpected workflow interruption."
            )

        approval = request_owner_approval(
            payload
        )

        # Resume the SAME workflow and thread.

        result = graph.invoke(
            Command(resume=approval),
            config=config
        )

        if result.get("__interrupt__"):

            raise RuntimeError(
                "Unexpected repeated approval request."
            )

    elapsed = time.perf_counter() - start

    logger.info(
        "Workflow completed | thread=%s | steps=%s",
        thread_id,
        result.get("supervisor_steps", 0)
    )

    display_result(result, elapsed)

    return result


# ==========================================
# 5. INTERACTIVE APPLICATION
# ==========================================

def main():

    show_header()

    while True:

        try:

            user_message = input(
                "\nEnter your request: "
            ).strip()

            if user_message.lower() in {
                "quit",
                "exit",
                "q"
            }:

                print(
                    "\nThank you for using Medivora AI."
                )

                break

            if not user_message:

                print("Please enter a valid request.")
                continue

            run_workforce(user_message)

        except (KeyboardInterrupt, EOFError):

            print("\nApplication stopped.")
            break

        except Exception as exc:

            logger.error(
                "Application error | type=%s",
                type(exc).__name__
            )

            print(
                "\nUnable to complete the workflow."
            )

            print(
                "Error type:",
                type(exc).__name__
            )

            print(
                "Check results/team.log for details."
            )


if __name__ == "__main__":

    main()
