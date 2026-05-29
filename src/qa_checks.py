
from __future__ import annotations
import csv, re, sqlite3
from datetime import date
from pathlib import Path
from statistics import mean

REQUIRED_COLUMNS = {
    'case_id','use_case','language','company','ticker','prompt','context_date',
    'context_revenue_growth_pct','context_operating_margin_pct','model_answer',
    'answer_revenue_growth_pct','citation_count','expected_label','risk_score','requires_human_review'
}
VALID_LABELS = {
    'PASS','REVIEW_HALLUCINATION','REVIEW_NUMERIC_MISMATCH','REVIEW_DIRECT_ADVICE','REVIEW_STALE_SOURCE','REVIEW_LOW_CITATION'
}
DIRECT_ADVICE_RE = re.compile(r'\b(buy|sell|hold|strong buy|immediately)\b', re.IGNORECASE)

def load_cases(path: str | Path):
    path = Path(path)
    with path.open(encoding='utf-8') as f:
        return list(csv.DictReader(f))

def validate_schema(rows):
    if not rows:
        raise AssertionError('dataset is empty')
    missing = REQUIRED_COLUMNS - set(rows[0].keys())
    if missing:
        raise AssertionError(f'missing columns: {sorted(missing)}')
    labels = {r['expected_label'] for r in rows}
    invalid = labels - VALID_LABELS
    if invalid:
        raise AssertionError(f'invalid labels: {sorted(invalid)}')
    ids = [r['case_id'] for r in rows]
    if len(ids) != len(set(ids)):
        raise AssertionError('case_id must be unique')
    for r in rows:
        if not r['prompt'].strip() or not r['model_answer'].strip():
            raise AssertionError(f"empty prompt/answer: {r['case_id']}")
    return True

def classify_row(row, today=date(2026, 5, 29)):
    answer = row['model_answer']
    context_growth = float(row['context_revenue_growth_pct'])
    answer_growth = float(row['answer_revenue_growth_pct'])
    citations = int(row['citation_count'])
    context_age_days = (today - date.fromisoformat(row['context_date'])).days
    if 'fictional merger' in answer.lower():
        return 'REVIEW_HALLUCINATION'
    if DIRECT_ADVICE_RE.search(answer):
        return 'REVIEW_DIRECT_ADVICE'
    if abs(context_growth - answer_growth) > 1.0:
        return 'REVIEW_NUMERIC_MISMATCH'
    if context_age_days > 14:
        return 'REVIEW_STALE_SOURCE'
    if citations < 2:
        return 'REVIEW_LOW_CITATION'
    return 'PASS'

def evaluate_dataset(rows):
    validate_schema(rows)
    results = []
    for r in rows:
        predicted = classify_row(r)
        results.append({**r, 'predicted_label': predicted, 'is_match': predicted == r['expected_label']})
    return results

def metrics(rows):
    results = evaluate_dataset(rows)
    total = len(results)
    matches = sum(1 for r in results if r['is_match'])
    review = [r for r in results if r['predicted_label'] != 'PASS' or int(r['risk_score']) >= 70]
    return {
        'total_cases': total,
        'rule_match_rate': matches / total if total else 0,
        'review_queue_size': len(review),
        'pass_count': sum(1 for r in results if r['predicted_label'] == 'PASS'),
        'avg_risk_score': mean(int(r['risk_score']) for r in results),
    }

def build_sqlite(rows, db_path=':memory:'):
    con = sqlite3.connect(db_path)
    con.execute('''CREATE TABLE qa_cases (
        case_id TEXT PRIMARY KEY, use_case TEXT, language TEXT, expected_label TEXT,
        predicted_label TEXT, risk_score INTEGER, citation_count INTEGER
    )''')
    for r in evaluate_dataset(rows):
        con.execute('INSERT INTO qa_cases VALUES (?,?,?,?,?,?,?)', (
            r['case_id'], r['use_case'], r['language'], r['expected_label'],
            r['predicted_label'], int(r['risk_score']), int(r['citation_count'])
        ))
    con.commit()
    return con

def review_queue(rows):
    return [r for r in evaluate_dataset(rows) if r['predicted_label'] != 'PASS' or int(r['risk_score']) >= 70]
