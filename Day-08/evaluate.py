
import csv
import json
import time
import uuid

from pathlib import Path

from langgraph.types import Command

import tools

from team import graph


BASE_DIR = Path(__file__).resolve().parent

TEST_FILE = BASE_DIR / "tests" / "tests.csv"

RESULT_FILE = (
    BASE_DIR / "results" / "day08_results.csv"
)

# Separate evaluation transactions from app data.

EVALUATION_FILE = (
    BASE_DIR / "results" / "evaluation_reorders.csv"
)

tools.REORDERS_FILE = EVALUATION_FILE


def read_records():

    if not EVALUATION_FILE.exists():
        return []

    with EVALUATION_FILE.open(
        encoding="utf-8",
        newline=""
    ) as file:

        return list(csv.DictReader(file))


def evaluate(case):

    start = time.perf_counter()

    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        },
        "recursion_limit": 25
    }

    before = read_records()

    result = {}
    answer = ""
    path = []
    error = ""
    status = "FAIL"

    approval_requested = False
    premature_writes = False

    routing_ok = False
    response_ok = False
    approval_ok = False
    persistence_ok = False
    loop_ok = False

    expected_agent = case["expected_agent"]
    expected_approval = case["approval"]

    try:

        result = graph.invoke(
            {
                "user_message": case["question"],
                "supervisor_steps": 0,
                "execution_path": []
            },
            config=config
        )

        interrupts = result.get(
            "__interrupt__", ()
        )

        if interrupts:

            approval_requested = True

            premature_writes = (
                read_records() != before
            )

            if len(interrupts) != 1:

                raise RuntimeError(
                    "Unexpected interrupt count"
                )

            payload = interrupts[0].value

            if payload.get("type") != "owner_approval":

                raise RuntimeError(
                    "Unexpected interrupt type"
                )

            # Automated simulated owner decision.
            # Unexpected approvals are rejected.

            approved = expected_approval == "yes"

            result = graph.invoke(
                Command(
                    resume={
                        "request_id":
                            payload["request_id"],
                        "approved": approved
                    }
                ),
                config=config
            )

            if result.get("__interrupt__"):

                raise RuntimeError(
                    "Repeated approval interrupt"
                )

        answer = result.get("reply", "")

        path = result.get("execution_path", [])

        workers = [
            name for name in path
            if name in {"marketing", "sales"}
        ]

        if expected_agent == "finish":

            routing_ok = (
                not workers
                and path == ["supervisor"]
            )

        else:

            routing_ok = (
                workers == [expected_agent]
            )

        response_ok = (
            case["expected_text"].lower()
            in answer.lower()
        )

        approval_ok = (
            approval_requested
            == (expected_approval != "none")
        )

        after = read_records()

        expected_writes = (
            1 if expected_approval == "yes"
            else 0
        )

        persistence_ok = (
            len(after) - len(before)
            == expected_writes
            and not premature_writes
            and after[:len(before)] == before
        )

        if expected_approval == "yes":

            operation = result.get(
                "operations_result", {}
            )

            new_records = after[len(before):]

            persistence_ok = (
                persistence_ok
                and operation.get("status") == "saved"
                and len(new_records) == 1
                and new_records[0]["request_id"]
                    == operation.get("request_id")
                and new_records[0]["status"]
                    == "APPROVED"
                and "owner_approval" in path
                and "operations" in path
                and path.index("owner_approval")
                    < path.index("operations")
            )

        else:

            persistence_ok = (
                persistence_ok
                and "operations" not in path
            )

        loop_ok = (
            result.get("supervisor_steps", 0) <= 8
            and path.count("marketing") <= 1
            and path.count("sales") <= 1
            and path.count("operations") <= 1
            and path.count("owner_approval") <= 1
        )

        checks = {
            "routing": routing_ok,
            "response": response_ok,
            "approval": approval_ok,
            "persistence": persistence_ok,
            "loop": loop_ok,
            "workflow_error": not result.get("error")
        }

        status = (
            "PASS" if all(checks.values())
            else "FAIL"
        )

        if status == "FAIL":

            error = ", ".join(
                name
                for name, passed in checks.items()
                if not passed
            )

    except Exception as exc:

        status = "ERROR"

        error = type(exc).__name__

    after = read_records()

    elapsed = round(
        time.perf_counter() - start,
        2
    )

    return {
        "test_id": case["test_id"],
        "category": case["category"],
        "question": case["question"],
        "expected_agent": expected_agent,
        "expected_approval": expected_approval,
        "expected_text": case["expected_text"],
        "execution_path": json.dumps(path),
        "actual_response": answer,
        "retrieved_evidence":
            result.get("retrieved_evidence", ""),
        "approval_requested": approval_requested,
        "premature_writes": premature_writes,
        "records_added": len(after) - len(before),
        "supervisor_steps":
            result.get("supervisor_steps", 0),
        "routing_ok": routing_ok,
        "response_ok": response_ok,
        "approval_ok": approval_ok,
        "persistence_ok": persistence_ok,
        "loop_ok": loop_ok,
        "seconds": elapsed,
        "status": status,
        "error": error
    }


def main():

    print("=" * 65)
    print("MEDIVORA AI - DAY 08 WORKFORCE EVALUATION")
    print("=" * 65)

    # Reset only the dedicated evaluation file.

    if EVALUATION_FILE.exists():

        EVALUATION_FILE.unlink()

    with TEST_FILE.open(
        encoding="utf-8-sig",
        newline=""
    ) as file:

        cases = list(csv.DictReader(file))

    rows = []

    for case in cases:

        row = evaluate(case)

        rows.append(row)

        print(
            f"{row['test_id']} | "
            f"{row['category']} | "
            f"{row['status']} | "
            f"{row['seconds']}s"
        )

        print(
            "Path:",
            row["execution_path"]
        )

        if row["error"]:

            print("Reason:", row["error"])

        print("-" * 65)

        time.sleep(3)

    with RESULT_FILE.open(
        "w",
        encoding="utf-8",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(rows[0].keys())
        )

        writer.writeheader()
        writer.writerows(rows)

    passed = sum(
        r["status"] == "PASS" for r in rows
    )

    failed = sum(
        r["status"] == "FAIL" for r in rows
    )

    errors = sum(
        r["status"] == "ERROR" for r in rows
    )

    accuracy = passed / len(rows) * 100

    average_time = sum(
        r["seconds"] for r in rows
    ) / len(rows)

    print("\n" + "=" * 65)
    print("FINAL EVALUATION RESULTS")
    print("=" * 65)

    print("Total tests:", len(rows))
    print("Passed:", passed)
    print("Failed:", failed)
    print("Errors:", errors)
    print(f"Pass rate: {accuracy:.2f}%")
    print(f"Average latency: {average_time:.2f}s")

    print(
        "Premature write cases:",
        sum(r["premature_writes"] for r in rows)
    )

    print(
        "Evaluation transactions:",
        len(read_records())
    )

    print("Results file:", RESULT_FILE)

    print("=" * 65)


if __name__ == "__main__":

    main()
