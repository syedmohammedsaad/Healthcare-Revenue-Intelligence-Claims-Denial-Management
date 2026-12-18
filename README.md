# Healthcare Revenue Intelligence & Claims Denial Management

A healthcare revenue-cycle analytics case study that identifies claim denial patterns, quantifies denied value, and prioritises payer and denial-reason interventions.

## Business questions
- Which payers, departments, and denial reasons drive the highest denied value?
- What share of submitted claim value is denied?
- Which denied claims should revenue-cycle teams investigate first?
- Where should process-improvement effort be focused?

## Visual overview

### Claim review workflow
```mermaid
flowchart TD
 A[Claim submitted] --> B{Payer adjudication}
 B -->|Paid| C[Close claim]
 B -->|Partial or denied| D[Capture denial reason]
 D --> E[Group by payer, department and reason]
 E --> F[Calculate denied value and denial rate]
 F --> G[Prioritise recovery worklist]
 G --> H[Root-cause review and corrective action]
```

### Denied value by reason
The following chart is calculated from the included synthetic claims sample.

```mermaid
xychart-beta
 title "Denied amount by reason"
 x-axis ["Missing docs","Eligibility","Coding","Medical need","Authorization"]
 y-axis "Denied amount" 0 --> 9000
 bar [8400,7500,6775,6250,4925]
```

### Portfolio mix by payer
```mermaid
pie showData
 title Denied amount by payer
 "MetroCare" : 18175
 "Evergreen Plan" : 9375
 "Northstar Health" : 6300
```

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

## Interactive Streamlit dashboard

[![Deploy on Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy?repository=https%3A%2F%2Fgithub.com%2Fsyedmohammedsaad%2FHealthcare-Revenue-Intelligence-Claims-Denial-Management&branch=main&mainModule=app.py)

The interactive dashboard is defined in `app.py`. To publish it, open the **Deploy on Streamlit** link, sign in to Streamlit Community Cloud with GitHub, select this repository, keep branch `main` and app file `app.py`, then deploy. Streamlit will provide the permanent public app URL after the deployment completes.

**Live demo:** Pending first-time Streamlit Community Cloud deployment. The repository and app are ready; the live URL will be added here after Streamlit completes deployment.

**Run locally**
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```
