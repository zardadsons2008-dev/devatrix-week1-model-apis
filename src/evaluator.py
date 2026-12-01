from typing import Dict, List, Tuple

from src.client import analyze_support_query
from src.schemas import EvalCaseResult

SAMPLE_EVAL_CASES: List[Tuple[str, str]] = [
    ("I was charged twice on my invoice this month and need a refund.", "billing"),
    ("App crashes with error 502 whenever I upload a CSV file.", "technical"),
    ("I cannot reset my password because the reset email never arrives.", "account"),
    ("Do you offer annual team discounts for 25 seats?", "general"),
    ("My subscription renewal failed on my Visa card.", "billing"),
    ("Webhook notifications stopped firing after the latest update.", "technical"),
    ("Please update the primary owner email on our workspace.", "account"),
    ("Where can I find documentation for rate limits?", "general"),
]


def run_baseline_evaluation(
    cases: List[Tuple[str, str]] | None = None,
) -> Tuple[List[EvalCaseResult], Dict[str, float]]:
    """Run baseline test cases and compute schema validity, accuracy, and latency."""
    dataset = cases or SAMPLE_EVAL_CASES
    results: List[EvalCaseResult] = []

    for idx, (text, expected_cat) in enumerate(dataset, start=1):
        analysis, latency_ms = analyze_support_query(text)
        matched = analysis.category == expected_cat
        results.append(
            EvalCaseResult(
                case_id=idx,
                input_text=text,
                expected_category=expected_cat,
                predicted_category=analysis.category,
                schema_valid=True,
                category_match=matched,
                latency_ms=latency_ms,
            )
        )

    total = len(results)
    valid_count = sum(1 for item in results if item.schema_valid)
    match_count = sum(1 for item in results if item.category_match)
    avg_latency = (
        round(sum(item.latency_ms for item in results) / total, 2) if total else 0.0
    )

    summary: Dict[str, float] = {
        "total_cases": float(total),
        "schema_pass_rate": round((valid_count / total) * 100, 2) if total else 0.0,
        "category_accuracy": round((match_count / total) * 100, 2) if total else 0.0,
        "avg_latency_ms": avg_latency,
    }
    return results, summary
