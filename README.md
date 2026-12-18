# Healthcare Revenue Intelligence & Claims Denial Management

A healthcare revenue-cycle analytics case study that identifies claim denial patterns, estimates recoverable revenue, and prioritises payer and denial-reason interventions.

## Business questions
- Which payers, departments, and denial reasons drive the highest denied value?
- What share of submitted claim value is denied?
- Which denied claims should revenue-cycle teams investigate first?
- Where should process-improvement effort be focused?

## Project structure
- `data/claims.csv` — illustrative synthetic claim-level data.
- `src/analyze_claims.py` — reproducible KPI and prioritisation analysis.
- `sql/claims_analysis.sql` — equivalent SQL analysis queries.
- `docs/data-dictionary.md` — field definitions and KPI logic.
- `docs/business-findings.md` — interpretation framework and recommended actions.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze_claims.py
```
Outputs are written to `outputs/`.

## Important
All records are synthetic and created for portfolio demonstration. They do not represent real patients, providers, insurers, or claims. This is an analytics demonstration, not a clinical, billing, or reimbursement decision system. No protected health information is used.

## Tools
Python, pandas, SQL, healthcare revenue-cycle KPIs.
