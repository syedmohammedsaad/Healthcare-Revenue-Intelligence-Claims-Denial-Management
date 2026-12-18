# Data dictionary

All rows are synthetic. Monetary values are illustrative units (not tied to a currency).

| Field | Meaning |
|---|---|
| claim_id | Unique synthetic claim identifier |
| service_date | Date of service |
| payer | Illustrative payer name |
| department | Hospital service department |
| claim_amount | Total submitted claim amount |
| denied_amount | Amount denied (0 to claim_amount) |
| denial_reason | Recorded denial category; blank when no denial |
| status | Paid, Partial, or Denied |
| days_to_resolution | Illustrative elapsed resolution days |

## KPI definitions
- Denied value: sum of denied_amount.
- Value-weighted denial rate: denied value divided by submitted value.
- Recovery worklist score: denied amount multiplied by (1 + days to resolution / 60). This is a transparent prioritisation heuristic, not a probability of recovery.
