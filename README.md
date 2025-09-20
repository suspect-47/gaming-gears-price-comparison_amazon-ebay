
# Gaming Gears Price & Ratings — Amazon vs eBay

End‑to‑end pipeline to scrape **gaming laptops, mice, Nintendo Switch, PS5, and Xbox** items from Amazon & eBay, normalize the results, and produce a side‑by‑side dataset for competitive analysis.

## What's inside

```
gaming-gears-scraper/
├─ notebooks/
│  ├─ gaming_gears_amazon.ipynb
│  ├─ gaming_gears_ebay.ipynb
│  └─ scheduled/
│     ├─ scheduled_scraping_gaming_gears_amazon.ipynb
│     └─ scheduled_scraping_gaming_gears_ebay.ipynb
├─ scripts/
│  ├─ combine_to_csv.py        # unify raw CSVs -> data/processed/gaming_gears_YYYY-MM-DD.csv
│  └─ quick_insights.py        # prints marketplace stats, top-rated, biggest price gaps
├─ sql/
│  └─ analysis.sql             # SQL equivalents of common insights
├─ data/
│  ├─ raw/                     # drop raw CSVs here (from notebooks)
│  └─ processed/               # auto-generated combined daily CSV
├─ .github/workflows/scrape.yml
├─ requirements.txt
├─ .gitignore
└─ LICENSE (MIT)
```

> **Note:** The four notebooks above are your originals (Amazon/eBay + two scheduled variants), kept as-is. The GitHub Action uses **papermill** to execute the two scheduled notebooks on a cron and commits the combined CSV into `data/processed/`.

## Quick start (local)

1. **Install deps**  
   ```bash
   python -m venv .venv && source .venv/bin/activate  # or use your preferred env
   pip install -r requirements.txt
   ```

2. **Run your scrapers** (produce raw CSVs into `data/raw/`).  
   - Execute `notebooks/gaming_gears_amazon.ipynb` and `notebooks/gaming_gears_ebay.ipynb`.  
   - Save per‑marketplace CSV exports into `data/raw/` (e.g., `amazon_laptop_YYYYMMDD.csv`, `ebay_ps5_YYYYMMDD.csv`).

3. **Combine & standardize**  
   ```bash
   python scripts/combine_to_csv.py
   ```
   Output is written to `data/processed/gaming_gears_YYYY-MM-DD.csv`.

4. **Print quick insights**  
   ```bash
   python scripts/quick_insights.py
   ```

## SQL workflow (DuckDB or SQLite)

If you prefer SQL:
```bash
# DuckDB example
pip install duckdb
duckdb
```
```sql
CREATE TABLE products AS
SELECT * FROM read_csv_auto('data/processed/gaming_gears_*.csv');
.read sql/analysis.sql
```

## GitHub Actions (automated schedule)

The workflow in `.github/workflows/scrape.yml` will:
- run daily at **06:05 UTC** (adjust cron inside the file)
- execute the **scheduled** notebooks with papermill
- combine all raw CSVs
- commit the new `data/processed/*.csv` back to the repo

> **Timezone tip:** 06:05 UTC is **02:05 AM** in America/Indiana/Indianapolis (subject to DST). Update the cron as you like.

### Secrets
If your notebooks require credentials (e.g., API keys, cookies), read them from environment variables and set those in the repo **Settings → Secrets and variables → Actions**.

## Data schema (standardized)

| column        | type    | description                                           |
|---------------|---------|-------------------------------------------------------|
| `title`       | string  | product name                                          |
| `price`       | float   | normalized numeric price                               |
| `rating`      | float   | average rating if available                            |
| `marketplace` | string  | `amazon` or `ebay`                                     |
| `category`    | string  | e.g., `laptop`, `mouse`, `nintendo`, `ps5`, `xbox`     |
| `url`         | string  | product URL (if scraped)                               |
| `reviews_count` | int   | number of reviews (if scraped)                         |
| `seller`      | string  | seller / store / shop (if scraped)                     |
| `sku`         | string  | SKU/ASIN/ID if known                                   |
| `scraped_at`  | iso8601 | recorded at combination time (UTC)                     |

## Responsible use & legal note

- Respect each site's **Terms of Service** and **robots.txt**.
- Keep request rates polite; add random delays.
- Avoid personally identifiable information (PII).
- If you plan to publish scraped data, ensure it’s permitted by the source.

## Roadmap ideas

- Add **DuckDB** in‑repo database for historical querying.
- Track **price deltas over time** per identical title.
- Simple **Streamlit** dashboard for price gaps and trendlines.
- Add marketplace‑specific **anti‑bot** hardening or headless browsers if needed.

---

**Author:** You 🕹️  
**License:** MIT
