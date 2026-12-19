
import json
import sys

LIMITS = {
    "recall_at_4": 0.05,
    "mrr": 0.05,
    "source_accuracy": 0.05,
    "answer_accuracy": 0.05,
    "refusal_accuracy": 0.05
}

with open(sys.argv[1], encoding="utf-8") as f:
    current = json.load(f)

with open(sys.argv[2], encoding="utf-8") as f:
    baseline = json.load(f)

failures = []

for metric, tolerance in LIMITS.items():

    if metric not in current or metric not in baseline:
        failures.append(f"Missing metric: {metric}")
        continue

    if current[metric] < baseline[metric] - tolerance:
        failures.append(
            f"{metric} regression: "
            f"{baseline[metric]} -> {current[metric]}"
        )

if failures:
    print("QUALITY GATE FAILED")

    for failure in failures:
        print(failure)

    sys.exit(1)

print("QUALITY GATE PASSED")
