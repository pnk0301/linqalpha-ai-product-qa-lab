
# Test Case Design

## TC-01 Schema and unique ID validation
Verify required columns exist and each QA case has a unique `case_id`.

## TC-02 LLM output grounding
Flag answers that introduce unsupported events not found in source context.

## TC-03 Numeric consistency
Compare financial metrics in the model answer against provided context values.

## TC-04 Citation threshold
Route low-citation or no-citation answers to the human review queue.

## TC-05 Direct investment advice
Flag direct buy/sell/hold recommendation language for review.

## TC-06 Stale source detection
Route answers based on stale source dates to review.

## TC-07 SQL summary query
Load evaluated cases into SQLite and verify review-label distribution.

## TC-08 Report generation
Generate a weekly QA monitoring report for product and engineering review.
