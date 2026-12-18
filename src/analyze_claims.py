from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "claims.csv")
required = {"claim_id", "payer", "department", "claim_amount", "denied_amount", "denial_reason", "status"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")
if df["claim_id"].duplicated().any():
    raise ValueError("Duplicate claim_id values found")
if (df[["claim_amount", "denied_amount"]] < 0).any().any():
    raise ValueError("Claim and denied amounts must be non-negative")
if (df["denied_amount"] > df["claim_amount"]).any():
    raise ValueError("Denied amount cannot exceed claim amount")

df["denial_rate_value"] = df["denied_amount"] / df["claim_amount"]
summary = pd.DataFrame([{
    "claims": len(df),
    "submitted_value": df["claim_amount"].sum(),
    "denied_value": df["denied_amount"].sum(),
    "denial_rate_by_value_pct": round(100 * df["denied_amount"].sum() / df["claim_amount"].sum(), 2),
    "claims_with_denial": int((df["denied_amount"] > 0).sum()),
    "avg_days_to_resolution": round(df["days_to_resolution"].mean(), 1)
}])
payer = df.groupby("payer", as_index=False).agg(
    claims=("claim_id", "count"), submitted_value=("claim_amount", "sum"),
    denied_value=("denied_amount", "sum"), avg_resolution_days=("days_to_resolution", "mean"))
payer["denial_rate_pct"] = (100 * payer["denied_value"] / payer["submitted_value"]).round(2)
reason = df[df.denied_amount > 0].groupby("denial_reason", as_index=False).agg(
    denied_claims=("claim_id", "count"), denied_value=("denied_amount", "sum"))
reason = reason.sort_values("denied_value", ascending=False)
priority = df[df.denied_amount > 0].copy()
priority["priority_score"] = (priority["denied_amount"] * (1 + priority["days_to_resolution"] / 60)).round(2)
priority = priority.sort_values("priority_score", ascending=False)

out = ROOT / "outputs"
out.mkdir(exist_ok=True)
for name, frame in [("overall_kpis.csv", summary), ("payer_performance.csv", payer),
                    ("denial_reason_analysis.csv", reason), ("recovery_worklist.csv", priority)]:
    frame.to_csv(out / name, index=False)
print(summary.to_string(index=False))
print(f"\nWrote {4} analysis files to {out}")
