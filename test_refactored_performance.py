import json
import os
import timeit

from refactored_calculator import calculate_total as refactored_calc

LEGACY_FILE = "legacy_perf.json"
RESULT_FILE = "refactored_perf.json"
RUNS = 100
REPEATS = 5
MAX_SECONDS = 1.0
ALLOWED_SLOWDOWN = 1.5   # refactored may be at most 1.5x slower than legacy

# Same data as test_performance.py, so the comparison is fair.
ITEMS = [
    {
        "price": 10.0 + i,
        "category": ["electronics", "clothing", "other"][i % 3],
    }
    for i in range(1000)
]


def test_refactored_performance():
    """Time the refactored calculator and compare it with the legacy time."""
    times = timeit.repeat(
        lambda: refactored_calc(ITEMS, 0.1, "premium", True),
        number=RUNS,
        repeat=REPEATS,
    )
    best = min(times)

    with open(RESULT_FILE, "w") as f:
        json.dump({"best_seconds": best, "runs": RUNS}, f, indent=2)

    print(f"\nRefactored: {best:.4f}s for {RUNS} runs")
    assert best < MAX_SECONDS

    # Compare with legacy if test_performance.py was run first
    if os.path.exists(LEGACY_FILE):
        with open(LEGACY_FILE, "r") as f:
            legacy = json.load(f)["best_seconds"]
        ratio = best / legacy
        print(f"Legacy: {legacy:.4f}s | Refactored is {ratio:.2f}x the legacy time")
        assert ratio <= ALLOWED_SLOWDOWN, "Refactored code is too slow"
