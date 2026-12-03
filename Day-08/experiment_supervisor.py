
import csv

from pathlib import Path

from team import supervisor, MAX_SUPERVISOR_STEPS


RESULTS = Path(__file__).resolve().parent / "results"

RESULTS.mkdir(exist_ok=True)


def unsafe_supervisor(state):

    return {
        "next_agent": "sales",
        "supervisor_steps":
            state.get("supervisor_steps", 0) + 1
    }


def simulate(router, limit=20):

    state = {
        "supervisor_steps": 0,
        "sales_done": True
    }

    worker_calls = 0

    for _ in range(limit):

        decision = router(state)

        state.update(decision)

        if decision["next_agent"] == "finish":

            return {
                "supervisor_calls":
                    state["supervisor_steps"],
                "repeated_worker_calls":
                    worker_calls,
                "termination": "normal"
            }

        worker_calls += 1

    return {
        "supervisor_calls":
            state["supervisor_steps"],
        "repeated_worker_calls":
            worker_calls,
        "termination": "external_limit"
    }


unsafe = simulate(unsafe_supervisor)

safe = simulate(supervisor)

limit_result = supervisor({
    "supervisor_steps": MAX_SUPERVISOR_STEPS
})


rows = [
    {
        "variant": "Unsafe supervisor simulation",
        **unsafe
    },
    {
        "variant": "Medivora guarded supervisor",
        **safe
    }
]


print("=" * 60)
print("SUPERVISOR LOOP PREVENTION EXPERIMENT")
print("=" * 60)

for row in rows:

    print(row)

print("\nExecution limit test:")

print(limit_result)

assert unsafe["termination"] == "external_limit"

assert safe["termination"] == "normal"

assert safe["repeated_worker_calls"] == 0

assert limit_result["next_agent"] == "finish"

assert limit_result["error"] == "supervisor_limit"

with (
    RESULTS / "supervisor_experiment.csv"
).open(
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

print("\nPASS: Supervisor safeguards verified.")
