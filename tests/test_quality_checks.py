
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / 'src'))
from qa_checks import load_cases, validate_schema, evaluate_dataset, metrics, review_queue, build_sqlite
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'synthetic_ai_research_cases.csv'

def test_schema_and_unique_ids():
    rows = load_cases(DATA)
    assert validate_schema(rows) is True
    assert len(rows) == 50

def test_rule_engine_matches_expected_labels():
    rows = load_cases(DATA)
    assert all(r['is_match'] for r in evaluate_dataset(rows))

def test_review_queue_is_generated():
    rows = load_cases(DATA)
    rq = review_queue(rows)
    assert len(rq) >= 15
    assert all(r['predicted_label'] != 'PASS' or int(r['risk_score']) >= 70 for r in rq)

def test_direct_advice_cases_are_flagged():
    rows = load_cases(DATA)
    flagged = [r for r in evaluate_dataset(rows) if r['predicted_label'] == 'REVIEW_DIRECT_ADVICE']
    assert len(flagged) == 3
    assert all('buy' in r['model_answer'].lower() for r in flagged)

def test_numeric_mismatch_cases_are_flagged():
    rows = load_cases(DATA)
    flagged = [r for r in evaluate_dataset(rows) if r['predicted_label'] == 'REVIEW_NUMERIC_MISMATCH']
    assert len(flagged) == 4

def test_metrics_are_reasonable():
    rows = load_cases(DATA)
    m = metrics(rows)
    assert m['total_cases'] == 50
    assert m['rule_match_rate'] == 1.0
    assert 0 < m['review_queue_size'] < m['total_cases']

def test_sqlite_summary_query():
    rows = load_cases(DATA)
    con = build_sqlite(rows)
    cur = con.execute("SELECT predicted_label, COUNT(*) FROM qa_cases GROUP BY predicted_label")
    counts = dict(cur.fetchall())
    assert counts['PASS'] == 30
    assert counts['REVIEW_HALLUCINATION'] == 5

def test_low_citation_is_flagged():
    rows = load_cases(DATA)
    flagged = [r for r in evaluate_dataset(rows) if r['predicted_label'] == 'REVIEW_LOW_CITATION']
    assert len(flagged) == 4

def test_stale_source_is_flagged():
    rows = load_cases(DATA)
    flagged = [r for r in evaluate_dataset(rows) if r['predicted_label'] == 'REVIEW_STALE_SOURCE']
    assert len(flagged) == 4

def test_pass_cases_avoid_direct_advice():
    rows = load_cases(DATA)
    passes = [r for r in evaluate_dataset(rows) if r['predicted_label'] == 'PASS']
    assert all('buy this stock immediately' not in r['model_answer'].lower() for r in passes)
