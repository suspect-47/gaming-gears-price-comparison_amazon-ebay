
#!/usr/bin/env python3
"""Combine Amazon & eBay scrape outputs into a single tidy CSV.

Expected input CSV schemas (flexible, columns will be auto-mapped by common aliases):
- price: price, Price, amount
- title: title, product_name, name
- rating: rating, ratings, stars
- marketplace: marketplace (if absent, inferred from filename)
- category: category, type (e.g., gaming laptop, mouse, nintendo switch, ps5, xbox)

Outputs:
- data/processed/gaming_gears_YYYY-MM-DD.csv
"""
import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
import re

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
PROC_DIR = Path(__file__).resolve().parents[1] / "data" / "processed"
PROC_DIR.mkdir(parents=True, exist_ok=True)

ALIASES = {
    "price": ["price","Price","amount","final_price","current_price"],
    "title": ["title","product_name","name","product","item"],
    "rating": ["rating","ratings","stars","star_rating","avg_rating"],
    "marketplace": ["marketplace","source","site"],
    "category": ["category","type","segment","family"],
    "url": ["url","link","product_url"],
    "reviews_count": ["reviews","reviews_count","num_reviews"],
    "seller": ["seller","store","shop"],
    "sku": ["sku","asin","item_id","product_id"]
}

def map_columns(df):
    out = {}
    for std, cands in ALIASES.items():
        for c in cands:
            if c in df.columns:
                out[std] = c
                break
    return out

def infer_marketplace_from_name(name: str) -> str:
    name = name.lower()
    if "amazon" in name:
        return "amazon"
    if "ebay" in name:
        return "ebay"
    return "unknown"

def load_files():
    frames = []
    for path in RAW_DIR.glob("*.csv"):
        try:
            df = pd.read_csv(path)
        except Exception:
            continue
        cols = map_columns(df)
        # add missing marketplace by filename
        if "marketplace" not in cols:
            df["marketplace"] = infer_marketplace_from_name(path.name)
            cols["marketplace"] = "marketplace"
        # add category if missing (infer from filename tokens)
        if "category" not in cols:
            cat = None
            tokens = re.split(r"[_\-\.]+", path.stem.lower())
            for t in tokens:
                if t in {"gaming","laptop","mouse","nintendo","switch","ps5","xbox"}:
                    cat = t if t != "gaming" else None
            df["category"] = cat
            cols["category"] = "category"
        # minimal rename to standardized schema
        wanted = ["title","price","rating","marketplace","category","url","reviews_count","seller","sku"]
        std = {}
        for w in wanted:
            if w in cols:
                std[w] = df[cols[w]]
            else:
                std[w] = np.nan
        frames.append(pd.DataFrame(std))
    return frames

def clean_prices(s):
    if pd.isna(s):
        return np.nan
    if isinstance(s, (int,float)):
        return float(s)
    # remove currency symbols and commas
    s = str(s)
    s = re.sub(r"[^0-9.]", "", s)
    try:
        return float(s) if s else np.nan
    except Exception:
        return np.nan

def main():
    frames = load_files()
    if not frames:
        print("No raw CSV files found in data/raw.")
        return
    df = pd.concat(frames, ignore_index=True)
    # normalize
    df["price"] = df["price"].map(clean_prices)
    # drop fully empty titles
    df = df.dropna(subset=["title"])
    # deduplicate on (title, marketplace) keeping cheapest
    df = df.sort_values(["title","marketplace","price"], ascending=[True, True, True])
    df = df.drop_duplicates(subset=["title","marketplace"], keep="first")
    # derive helpers
    df["scraped_at"] = datetime.utcnow().isoformat(timespec="seconds") + "Z"
    # export
    out = PROC_DIR / f"gaming_gears_{datetime.utcnow().date().isoformat()}.csv"
    df.to_csv(out, index=False)
    print(f"Wrote {out} with {len(df)} rows.")

if __name__ == "__main__":
    main()
