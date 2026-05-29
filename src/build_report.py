
from pathlib import Path
from collections import Counter
from qa_checks import load_cases, evaluate_dataset, metrics, review_queue
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'synthetic_ai_research_cases.csv'
OUT = ROOT / 'reports' / 'AI_PRODUCT_QA_REPORT.md'

def main():
    rows = load_cases(DATA)
    evaluated = evaluate_dataset(rows)
    m = metrics(rows)
    by_label = Counter(r['predicted_label'] for r in evaluated)
    rq = review_queue(rows)
    lines = ['# AI Product QA Monitoring Report', '', 'This report uses synthetic investment-research QA data only. No real customer, financial, or LinqAlpha data is included.', '', '## Summary']
    lines += [f"- Total cases: {m['total_cases']}", f"- Rule match rate: {m['rule_match_rate']:.3f}", f"- Review queue size: {m['review_queue_size']}", f"- PASS count: {m['pass_count']}", f"- Average risk score: {m['avg_risk_score']:.1f}"]
    lines += ['', '## Predicted Label Distribution']
    for label, count in sorted(by_label.items()):
        lines.append(f'- {label}: {count}')
    lines += ['', '## Top Review Queue Examples']
    for r in rq[:10]:
        lines.append(f"- {r['case_id']} | {r['use_case']} | {r['predicted_label']} | risk={r['risk_score']}")
    lines += ['', '## QA Controls', '- Schema and unique ID validation', '- Citation threshold check', '- Numeric consistency check between context and model answer', '- Direct investment-advice phrase detection', '- Stale source detection', '- Human review queue generation']
    OUT.write_text('\n'.join(lines), encoding='utf-8')
    print(OUT)
if __name__ == '__main__':
    main()
