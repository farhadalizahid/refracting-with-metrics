# AI Refactor Metrics

An AI-assisted refactoring lab that proves a refactor actually helped, using numbers instead of opinions.

A legacy order calculator (deeply nested conditions) is refactored into a clean Strategy-pattern design. The refactor is written with AI assistance, then **verified by scripts**: correctness tests, code-quality metrics (radon), and performance tests decide whether it is accepted.

## Why this project

AI can produce code that looks cleaner but quietly changes behavior or gets slower. This project adds an objective gate:

1. Measure the old code (baseline).
2. Refactor it with AI help, guided by `refactor_instructions.md`.
3. Verify the behavior is identical.
4. Re-measure quality and speed, then compare before vs after.

## Project structure

```
ai-refactor/
├── legacy_calculator.py              # Old nested code (the "before")
├── refactored_calculator.py          # Strategy-pattern version (the "after")
├── refactor_instructions.md          # Guidelines given to the AI
├── measure_metrics.py                # Measures a file with radon, saves JSON
├── compare_metrics.py                # Before vs after table
├── test_correctness.py               # Old and new give identical results
├── test_performance.py               # Times the legacy code
└── test_refactored_performance.py    # Times the refactored code and compares
```

## What was refactored

- `DiscountStrategy` abstract base class (`ABC` + `@abstractmethod`)
- One strategy class per category: electronics, clothing, default
- Dictionary lookup instead of nested if/else to pick the strategy
- `process_order` simplified with early returns
- Type hints and docstrings added

## Metrics measured

| Metric | Meaning | Better when |
|---|---|---|
| Cyclomatic complexity | Number of decision paths | Lower |
| Maintainability index | 0-100 ease of maintenance | Higher |
| Halstead difficulty / effort | Mental effort to read the code | Lower |
| Raw metrics | LOC, SLOC, comments, blank lines | Depends |
| Speed | Best time of 5 measurements | Lower |

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install radon pytest
```

## Usage

**1. Check correctness first (most important)**
```bash
pytest test_correctness.py
```

**2. Check performance (run legacy first)**
```bash
pytest -s test_performance.py
pytest -s test_refactored_performance.py
```

**3. Measure and compare quality metrics**
```bash
python measure_metrics.py legacy_calculator.py legacy.json
python measure_metrics.py refactored_calculator.py refactored.json
python compare_metrics.py legacy.json refactored.json
```

## Acceptance rule

A refactor is accepted when:

- All correctness tests pass
- Complexity goes down and maintainability goes up
- The refactored code is no more than 1.5x slower than legacy
- A human has reviewed the code

## Results

Fill this in with your own numbers.

| Metric | Legacy | Refactored | Change |
|---|---|---|---|
| Cyclomatic complexity (avg) | | | |
| Maintainability index | | | |
| Halstead difficulty | | | |
| Lines of code | | | |
| Speed (best of 5, 100 runs) | | | |

## Lessons learned

- **Measure, don't assume.** The first refactored version looked cleaner but was several times slower, because a new default strategy object was created for every item and the rate was recalculated for every item. The performance test caught it. Creating the default strategy once and calculating each category's rate once per order fixed it.
- Always measure before refactoring.
- Use automated tests to prove behavior did not change.
- AI tools assist, but human validation is required.
- Reducing complexity directly improves maintainability.

## Tech stack

Python, radon, pytest, timeit
