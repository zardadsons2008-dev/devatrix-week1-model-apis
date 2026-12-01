import json
from typing import Any, Dict

from src.client import analyze_support_query
from src.evaluator import run_baseline_evaluation


def run_demo_and_eval() -> Dict[str, Any]:
    """Run a single structured triage demo followed by baseline evaluation."""
    sample_query = (
        "Our dashboard shows timeout error 504 whenever we export more than "
        "5,000 rows, and our team is blocked before client review."
    )
    structured_result, demo_latency_ms = analyze_support_query(sample_query)
    eval_results, summary = run_baseline_evaluation()

    report: Dict[str, Any] = {
        "demo_latency_ms": demo_latency_ms,
        "demo_structured_output": structured_result.model_dump(),
        "baseline_summary": summary,
        "evaluation_cases": [item.model_dump() for item in eval_results],
    }
    return report


if __name__ == "__main__":
    output_report = run_demo_and_eval()
    print(json.dumps(output_report, indent=2))
