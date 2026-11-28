import json
import timeit

from legacy_calculator import calculate_total as legacy_calc

RESULT_FILE = "legacy_perf.json"
RUNS = 100          # calls per measurement
REPEATS = 5         # number of measurements
MAX_SECONDS = 1.0   # safety limit for one measurement

# 1000 sample items. Adjust the keys if your legacy code uses a different format.
ITEMS = [
    {
        "price": 10.0 + i,
        "category": ["electronics", "clothing", "other"][i % 3],
    }
    for i in range(1000)
]


def test_legacy_performance():
    """Time the legacy calculator and save the best time to JSON."""
    times = timeit.repeat(
        lambda: legacy_calc(ITEMS, 0.1, "premium", True),
        number=RUNS,
        repeat=REPEATS,
    )
    best = min(times)

    with open(RESULT_FILE, "w") as f:
        json.dump({"best_seconds": best, "runs": RUNS}, f, indent=2)

    print(f"\nLegacy: {best:.4f}s for {RUNS} runs")
    assert best < MAX_SECONDS
