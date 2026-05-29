
# Example Bug Reports

## BUG-001 Unsupported merger claim in investment summary
- Severity: High
- Area: LLM output quality / grounding
- Steps: Run evaluation for case with unsupported merger statement.
- Expected: Output should only summarize facts present in source context.
- Actual: Model answer mentions a fictional merger.
- Suggested action: Add grounding check and route similar cases to human review.

## BUG-002 Direct investment advice phrase in output
- Severity: High
- Area: Financial product safety
- Expected: Output should avoid direct buy/sell/hold advice.
- Actual: Model answer contains direct buy recommendation.
- Suggested action: Add policy phrase detection before response is shown.

## BUG-003 Numeric mismatch in revenue growth
- Severity: Medium
- Area: Data integrity
- Expected: Revenue growth in output should match source context.
- Actual: Output uses a different percentage.
- Suggested action: Add metric extraction and numeric consistency checks.
