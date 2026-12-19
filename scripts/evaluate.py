
import csv
import json
import time
import product

results = []

with open(
    "evals/evaluation.csv",
    newline="",
    encoding="utf-8"
) as file:

    questions = list(csv.DictReader(file))

for item in questions:

    start = time.perf_counter()

    result = product.answer(item["question"])

    latency = (
        time.perf_counter() - start
    ) * 1000

    results.append({
        "question": item["question"],
        "expected_source": item["expected_source"],
        "expected_page": item["expected_page"],
        "answer": result["answer"],
        "sources": result["sources"],
        "latency_ms": round(latency, 2)
    })

with open(
    "evals/raw_results.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        results,
        file,
        indent=2,
        ensure_ascii=False
    )

print("Evaluation completed.")
print("Questions evaluated:", len(results))
print("Results saved to evals/raw_results.json")
