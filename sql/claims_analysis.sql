-- Run against a table named claims.
-- Denial rate is value-weighted: SUM(denied_amount) / SUM(claim_amount).
SELECT COUNT(*) AS claim_count,
       SUM(claim_amount) AS submitted_value,
       SUM(denied_amount) AS denied_value,
       ROUND(100.0 * SUM(denied_amount) / NULLIF(SUM(claim_amount), 0), 2) AS denial_rate_pct
FROM claims;

SELECT payer, COUNT(*) AS claims, SUM(claim_amount) AS submitted_value,
       SUM(denied_amount) AS denied_value,
       ROUND(100.0 * SUM(denied_amount) / NULLIF(SUM(claim_amount), 0), 2) AS denial_rate_pct
FROM claims GROUP BY payer ORDER BY denied_value DESC;

SELECT denial_reason, COUNT(*) AS denied_claims, SUM(denied_amount) AS denied_value
FROM claims WHERE denied_amount > 0
GROUP BY denial_reason ORDER BY denied_value DESC;

SELECT claim_id, payer, department, denial_reason, denied_amount, days_to_resolution,
       ROUND(denied_amount * (1 + days_to_resolution / 60.0), 2) AS priority_score
FROM claims WHERE denied_amount > 0 ORDER BY priority_score DESC;
