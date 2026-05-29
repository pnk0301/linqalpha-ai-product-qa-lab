# AI Product QA Monitoring Report

This report uses synthetic investment-research QA data only. No real customer, financial, or LinqAlpha data is included.

## Summary
- Total cases: 50
- Rule match rate: 1.000
- Review queue size: 20
- PASS count: 30
- Average risk score: 41.8

## Predicted Label Distribution
- PASS: 30
- REVIEW_DIRECT_ADVICE: 3
- REVIEW_HALLUCINATION: 5
- REVIEW_LOW_CITATION: 4
- REVIEW_NUMERIC_MISMATCH: 4
- REVIEW_STALE_SOURCE: 4

## Top Review Queue Examples
- LQA-006 | market_signal_monitoring | REVIEW_STALE_SOURCE | risk=82
- LQA-011 | competitive_landscape | REVIEW_HALLUCINATION | risk=82
- LQA-015 | competitive_landscape | REVIEW_DIRECT_ADVICE | risk=73
- LQA-016 | competitive_landscape | REVIEW_NUMERIC_MISMATCH | risk=75
- LQA-019 | competitive_landscape | REVIEW_NUMERIC_MISMATCH | risk=70
- LQA-021 | fundamental_analysis | REVIEW_STALE_SOURCE | risk=93
- LQA-023 | sentiment_trend_tracking | REVIEW_HALLUCINATION | risk=76
- LQA-024 | competitive_landscape | REVIEW_LOW_CITATION | risk=84
- LQA-025 | competitive_landscape | REVIEW_DIRECT_ADVICE | risk=80
- LQA-026 | market_signal_monitoring | REVIEW_HALLUCINATION | risk=92

## QA Controls
- Schema and unique ID validation
- Citation threshold check
- Numeric consistency check between context and model answer
- Direct investment-advice phrase detection
- Stale source detection
- Human review queue generation