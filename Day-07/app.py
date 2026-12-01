
import uuid

from langgraph.types import Command
from graph import graph


print("=" * 60)
print("MEDIVORA AI - PHARMACY OPERATIONS COPILOT")
print("Day 07 - Hand-offs and Owner Approval")
print("Synthetic demonstration only")
print("=" * 60)


while True:

    message = input(
        "\nStaff request (or 'quit'): "
    ).strip()

    if message.lower() == "quit":
        print("Medivora AI stopped.")
        break

    if not message:
        print("Please enter a valid request.")
        continue

    # Unique thread for every request
    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }

    try:

        # Start workflow
        result = graph.invoke(
            {"message": message},
            config
        )

        # Check whether owner approval is required
        if result.get("__interrupt__"):

            order = result[
                "__interrupt__"
            ][0].value["order"]

            print("\n" + "-" * 50)
            print("OWNER APPROVAL REQUIRED")
            print("-" * 50)

            print("Request ID:", order["request_id"])
            print("Staff:", order["staff_name"])
            print("Item:", order["item"])
            print("Quantity:", order["quantity"])
            print("Unit Price: INR", order["unit_price"])
            print("Total: INR", order["total"])

            print("-" * 50)

            # Collect owner decision
            while True:

                decision = input(
                    "\nApprove reorder? (yes/no): "
                ).strip().lower()

                if decision in ("yes", "no"):
                    break

                print("Please enter yes or no.")

            # Resume the same workflow
            result = graph.invoke(
                Command(resume=decision),
                config
            )

        print(
            "\nMedivora AI:",
            result.get("reply", "No response generated.")
        )

    except Exception as e:

        print("\nRequest could not be processed.")
        print("Error type:", type(e).__name__)
        print("Error details:", str(e))
        print(
            "Provide a staff name, supported item "
            "and valid quantity."
        )
