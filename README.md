# NetBird GTM Experiment Test Planner

Synthetic learning project. This repository uses synthetic demo data only and was built for learning and portfolio practice. It is not production software and contains no real company, customer, candidate or employee data.

## Purpose

Plans go to market tests with a clear hypothesis, primary metric, guardrails, sample size estimate and a scale or stop decision rule.

## Features

- Estimates required sample size from baseline rate and minimum detectable effect
- Scores test readiness from hypothesis clarity, tracking, owner and decision date
- Evaluates results with lift and a simple significance check before scaling
- Checks guardrail metrics so a winning test never harms support or retention

## How to run

```bash
python3 main.py
```

## How to test

```bash
python3 -m unittest test_main.py -v
```

## Architecture

```mermaid
flowchart LR
    A[GTM hypothesis and metric] --> B[Sample size and readiness]
    B --> C[Lift and guardrail check]
    C --> D[Scale iterate stop decision]
```

Records stay as plain dictionaries and lists. Calculations are rule based and deterministic, scoring is separated from reporting, and sorted output keeps every review repeatable.

## Files

- `main.py` contains the deterministic standard library implementation and demo.
- `test_main.py` contains unit tests for the core logic.
- `ARCHITECTURE.md` explains design choices, data flow and limitations.
- `config.json` holds the small set of review thresholds and settings.

## Limitations

- Demo data is small, so results show logic rather than real operating performance.
- Excel and Sheets remain the review surface for an operations team, this code supports clean inputs and checks.
- A real deployment would need access control, audit history, backups and owner approval.
