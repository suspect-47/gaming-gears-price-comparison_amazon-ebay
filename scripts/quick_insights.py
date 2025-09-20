
#!/usr/bin/env python3
"""Compute quick insights from the latest processed CSV."""
import pandas as pd
from pathlib import Path

PROC_DIR = Path(__file__).resolve().parents[1] / "data" / "processed"
outs = sorted(PROC_DIR.glob("gaming_gears_*.csv"))
if not outs:
    print("No processed CSV found. Run scripts/combine_to_csv.py first.")
    raise SystemExit(0)

latest = outs[-1]
df = pd.read_csv(latest)

print(f"Insights for: {latest.name}\n")

# Price overview
print("Price overview by marketplace (mean, median, min, max):")
summary = df.groupby("marketplace")["price"].agg(["mean","median","min","max","count"]).round(2)
print(summary.to_string())
print()

# Top 10 best-rated (ties by price asc)
if "rating" in df.columns:
    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    top = df.dropna(subset=["rating"]).sort_values(["rating","price"], ascending=[False, True]).head(10)
    if not top.empty:
        print("Top 10 best-rated products:")
        print(top[["title","marketplace","rating","price"]].to_string(index=False))
        print()

# Head-to-head matches (same title on both marketplaces) price delta
pivot = df.pivot_table(index="title", columns="marketplace", values="price", aggfunc="min")
if set(pivot.columns) >= {"amazon","ebay"}:
    comp = pivot.dropna(subset=["amazon","ebay"]).copy()
    comp["delta"] = comp["amazon"] - comp["ebay"]
    cheaper_counts = {
        "amazon_cheaper": int((comp["delta"] < 0).sum()),
        "ebay_cheaper": int((comp["delta"] > 0).sum()),
        "tie": int((comp["delta"] == 0).sum())
    }
    print("Amazon vs eBay (number of overlapping titles where each is cheaper):")
    print(cheaper_counts)
    print()
    # show 10 biggest gaps
    gap = comp.assign(abs_gap=comp["delta"].abs()).sort_values("abs_gap", ascending=False).head(10)
    print("Top 10 largest price gaps (abs):")
    print(gap[["amazon","ebay","delta"]].round(2).to_string())
