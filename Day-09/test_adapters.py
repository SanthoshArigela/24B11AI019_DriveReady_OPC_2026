
import json
from uuid import uuid4

from adapters import (
    get_worksheet,
    request_exists,
    process_approved_reorder
)

print("=" * 60)
print("MEDIVORA AI - DAY 09 INTEGRATION TESTS")
print("=" * 60)

results = []

reorder = {
    "request_id": f"TEST-{uuid4()}",
    "staff_name": "Ravi",
    "item": "bandages",
    "quantity": 20,
    "unit_price": 50
}


def record_result(name, passed):
    results.append({
        "test": name,
        "passed": bool(passed)
    })

    print(f"{name}: {'PASS' if passed else 'FAIL'}")


# TEST 1: Google Sheets connectivity

print("\nTEST 1 - Google Sheets Connectivity")

worksheet = get_worksheet()

record_result(
    "Worksheet connectivity",
    worksheet.title == "Reorders"
)


# TEST 2: Unauthorized reorder protection

print("\nTEST 2 - Approval Protection")

result = process_approved_reorder(
    reorder,
    approval=False
)

print(result)

record_result(
    "Unauthorized request blocked",
    result["status"] == "APPROVAL_REQUIRED"
)

record_result(
    "No unauthorized record created",
    not request_exists(reorder["request_id"])
)


# TEST 3: Approved reorder integration

print("\nTEST 3 - Approved Demo Reorder")

confirmation = input(
    "Save a synthetic reorder and send a test email? "
    "(yes/no): "
).strip().lower()

if confirmation != "yes":
    print("Live integration tests cancelled.")
    raise SystemExit(0)

result = process_approved_reorder(
    reorder,
    approval=True
)

print(json.dumps(result, indent=2))

record_result(
    "Approved reorder saved",
    request_exists(reorder["request_id"])
)

record_result(
    "Gmail notification accepted",
    result.get("gmail", {}).get("status") == "EMAIL_SENT"
)


# TEST 4: Duplicate prevention

print("\nTEST 4 - Duplicate Prevention")

duplicate_result = process_approved_reorder(
    reorder,
    approval=True
)

print(duplicate_result)

record_result(
    "Duplicate request skipped",
    duplicate_result["status"] == "DUPLICATE_SKIPPED"
)

ids = worksheet.col_values(1)[1:]

record_result(
    "Exactly one reorder record",
    ids.count(reorder["request_id"]) == 1
)

record_result(
    "Duplicate email suppressed",
    duplicate_result.get("email_status") == "NOT_SENT"
)


# FINAL SUMMARY

passed = sum(r["passed"] for r in results)
total = len(results)

print("\n" + "=" * 60)
print("INTEGRATION TEST SUMMARY")
print("=" * 60)

print("Total tests:", total)
print("Passed:", passed)
print("Failed:", total - passed)
print(f"Success rate: {passed / total * 100:.2f}%")

from pathlib import Path

output = Path(__file__).resolve().parent / "results"
output.mkdir(exist_ok=True)

result_file = output / f"adapter_tests_{uuid4()}.json"

result_file.write_text(
    json.dumps({
        "request_id": reorder["request_id"],
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "results": results
    }, indent=2),
    encoding="utf-8"
)

print("Evidence saved:", result_file)
