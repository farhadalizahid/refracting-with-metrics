import json
import sys

from radon.complexity import cc_visit
from radon.metrics import mi_visit, h_visit
from radon.raw import analyze


def analyze_file(filename):
    """
    Analyze a Python file and return a dictionary with:
    - cyclomatic_complexity: average CC
    - maintainability_index: MI score
    - halstead_metrics: difficulty and effort
    - raw_metrics: lines of code, comments, etc.
    """
    with open(filename, "r") as f:
        code = f.read()

    # Cyclomatic complexity: one result per function/method
    cc_results = cc_visit(code)
    if cc_results:
        cc_avg = sum(block.complexity for block in cc_results) / len(cc_results)
    else:
        cc_avg = 0

    # Maintainability index (0-100, higher is better)
    mi_score = mi_visit(code, multi=True)

    # Halstead metrics
    halstead = h_visit(code)

    # Raw metrics (lines of code, comments, blank lines)
    raw = analyze(code)

    return {
        "file": filename,
        "cyclomatic_complexity": round(cc_avg, 2),
        "functions": {
            block.name: block.complexity for block in cc_results
        },
        "maintainability_index": round(mi_score, 2),
        "halstead_metrics": {
            "difficulty": round(halstead.total.difficulty, 2),
            "effort": round(halstead.total.effort, 2),
        },
        "raw_metrics": {
            "loc": raw.loc,
            "lloc": raw.lloc,
            "sloc": raw.sloc,
            "comments": raw.comments,
            "blank": raw.blank,
        },
    }


def save_metrics(metrics, output_file):
    """Save metrics to a JSON file."""
    with open(output_file, "w") as f:
        json.dump(metrics, f, indent=2)


if _name_ == "_main_":
    if len(sys.argv) != 3:
        print("Usage: python measure_metrics.py <input_file.py> <output.json>")
        sys.exit(1)

    result = analyze_file(sys.argv[1])
    save_metrics(result, sys.argv[2])
    print(json.dumps(result, indent=2))
