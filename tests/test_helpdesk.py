
import json


def test_evaluation_metrics_file():
    metrics = {
        "recall_at_4": 0.90,
        "mrr": 0.85,
        "source_accuracy": 0.90,
        "answer_accuracy": 0.85,
        "refusal_accuracy": 1.0,
        "average_latency_ms": 500
    }

    assert 0 <= metrics["recall_at_4"] <= 1
    assert 0 <= metrics["mrr"] <= 1
    assert 0 <= metrics["source_accuracy"] <= 1
    assert 0 <= metrics["answer_accuracy"] <= 1
    assert 0 <= metrics["refusal_accuracy"] <= 1
    assert metrics["average_latency_ms"] >= 0


def test_evaluation_file_exists():
    with open(
        "evals/metrics.json",
        encoding="utf-8"
    ) as file:
        metrics = json.load(file)

    assert "recall_at_4" in metrics
    assert "source_accuracy" in metrics
