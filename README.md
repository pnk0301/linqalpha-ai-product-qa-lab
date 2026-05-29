
# LinqAlpha AI Product QA Lab

Personal portfolio project for an entry-level QA Analyst role in AI product quality.

This project uses **synthetic investment-research QA data only**. It does not include real customer data, proprietary financial data, or LinqAlpha internal data.

## What it demonstrates

- LLM output quality checks for AI-powered investment research workflows
- Data integrity validation for synthetic research cases
- Numeric consistency checks between source context and model answers
- Citation threshold checks and stale-source detection
- Direct investment-advice phrase detection
- Human review queue generation
- Python/pytest automation and SQLite summary queries

## Quick start

```bash
python -m pip install -r requirements.txt
pytest -q
PYTHONPATH=src python src/build_report.py
```

## Portfolio result

- Dataset: 50 synthetic cases
- Use cases: market signal monitoring, company screening, fundamental analysis, sentiment/trend tracking, competitive landscape
- Tests: 10 pytest checks
- QA report: `reports/AI_PRODUCT_QA_REPORT.md`

## Why this matters for QA Analyst work

For an AI product used in investment research, QA cannot stop at checking whether a page loads. It needs to verify model output quality, data integrity, source grounding, risky recommendation language, and whether ambiguous cases are routed to human review.
