import json
import sys


# (label, getter, True if a LOWER value is better)
METRICS = [
    ("Cyclomatic complexity (avg)", lambda m: m["cyclomatic_complexity"], True),
    ("Maintainability index", lambda m: m["maintainability_index"], False),
    ("Halstead difficulty", lambda m: m["halstead_metrics"]["difficulty"], True),
    ("Halstead effort", lambda m: m["halstead_metrics"]["effort"], True),
    ("Lines of code (LOC)", lambda m: m["raw_metrics"]["loc"], True),
    ("Source lines (SLOC)", lambda m: m["raw_metrics"]["sloc"], True),
    ("Comments", lambda m: m["raw_metrics"]["comments"], False),
]


def load(path):
    with open(path, "r") as f:
        return json.load(f)


def verdict(before, after, lower_is_better):
    if before == after:
        return "same"
    improved = after < before if lower_is_better else after > before
    return "better" if improved else "worse"


def compare(before, after):
    print(f"{'Metric':<30}{'Before':>12}{'After':>12}{'Change':>10}  Result")
    print("-" * 74)

    better = worse = 0
    for label, getter, lower_is_better in METRICS:
        b = getter(before)
        a = getter(after)
        change = ((a - b) / b * 100) if b else 0
        result = verdict(b, a, lower_is_better)
        if result == "better":
            better += 1
        elif result == "worse":
            worse += 1
        print(f"{label:<30}{b:>12.2f}{a:>12.2f}{change:>9.1f}%  {result}")

    print("-" * 74)
    print(f"Improved: {better} | Worse: {worse}")

    # Per-function complexity
    print("\nPer-function complexity:")
    print(f"{'Function':<30}{'Before':>12}{'After':>12}")
    names = sorted(set(before.get("functions", {})) | set(after.get("functions", {})))
    for name in names:
        b = before.get("functions", {}).get(name, "-")
        a = after.get("functions", {}).get(name, "-")
        print(f"{name:<30}{str(b):>12}{str(a):>12}")

    return worse == 0


if__name__ == "__main__":
    before_file = sys.argv[1] if len(sys.argv) > 1 else "legacy.json"
    after_file = sys.argv[2] if len(sys.argv) > 2 else "refactored.json"

    ok = compare(load(before_file), load(after_file))
    print("\nRESULT:", "refactor accepted" if ok else "refactor needs review")
    sys.exit(0 if ok else 1)
