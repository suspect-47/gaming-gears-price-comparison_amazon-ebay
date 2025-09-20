
# 🎮 Gaming Gears Price & Ratings - Amazon vs eBay  

This project is an **end-to-end data pipeline** that collects, organizes, and analyzes prices and ratings of gaming products (Laptops, Mice, Nintendo Switch, PS5, Xbox) from **Amazon** and **eBay**.  
It provides **side-by-side comparisons** between marketplaces to support **competitive analysis and consumer insights**.

--

## 📌 Objectives
- **Collect data** on gaming gear from Amazon and eBay (price, product name, ratings).  
- **Organize data** into a structured, reusable format.  
- **Automate scraping** on a daily schedule using GitHub Actions.  
- **Enable analysis** with SQL and Python to extract insights (e.g., which marketplace is cheaper, top-rated products, biggest gaps).  

--

## ⚙️ Methods
1. **Web Scraping**  
   - Python notebooks use `requests` + `BeautifulSoup` to extract product details.  
   - Separate scrapers for **Amazon** and **eBay**.  

2. **Data Cleaning & Standardization**  
   - Normalize column names (price, title, rating, marketplace, category).  
   - Convert prices to numeric, handle missing ratings, deduplicate products.  

3. **Data Storage**  
   - Raw CSVs saved in `data/raw/`.  
   - Processed, standardized CSV written daily to `data/processed/`.  

4. **Automation**  
   - GitHub Actions runs **scheduled notebooks** daily (using `papermill`).  
   - A script combines the outputs into one clean CSV for analysis.  

5. **Analysis & Insights**  
   - Python (`pandas`) provides quick insights:  
     - Average and median prices by marketplace.  
     - Top-rated products.  
     - Head-to-head price comparisons for the same items.  
   - SQL queries (in `sql/analysis.sql`) allow deeper exploration.  

--

## 🛠️ Repository Structure
```
gaming-gears-scraper/
├─ notebooks/
│  ├─ gaming_gears_amazon.ipynb
│  ├─ gaming_gears_ebay.ipynb
│  └─ scheduled/
│     ├─ scheduled_scraping_gaming_gears_amazon.ipynb
│     └─ scheduled_scraping_gaming_gears_ebay.ipynb
├─ scripts/
│  ├─ combine_to_csv.py
│  └─ quick_insights.py
├─ sql/
│  └─ analysis.sql
├─ data/
│  ├─ raw/
│  └─ processed/
├─ .github/workflows/scrape.yml
├─ requirements.txt
├─ README.md
└─ LICENSE
```

--

## 🚀 How to Use
### 1. Setup  
```bash
git clone https://github.com/<your-username>/gaming-gears-price-comparison.git
cd gaming-gears-price-comparison
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Run Scrapers Locally  
Execute the notebooks:  
- `notebooks/gaming_gears_amazon.ipynb`  
- `notebooks/gaming_gears_ebay.ipynb`  

Export the scraped data as CSVs into `data/raw/`.

### 3. Combine & Clean  
```bash
python scripts/combine_to_csv.py
```
Output:  
`data/processed/gaming_gears_YYYY-MM-DD.csv`

### 4. Generate Insights  
```bash
python scripts/quick_insights.py
```

### 5. SQL Analysis  
Run queries from `sql/analysis.sql` in SQLite, DuckDB, or any SQL engine.

---

## 📊 Insights you may derive,
- **Average PS5 price**: Cheaper on eBay by ~15%.  
- **Top-rated gaming laptop**: Amazon has more reviews, but eBay often lists at a lower price.  
- **Biggest price gap**: One Xbox bundle was **$120 cheaper** on Amazon.  

--

## ⏱️ Automation
The GitHub Actions workflow (`.github/workflows/scrape.yml`) runs daily:  
- Executes the two **scheduled notebooks**.  
- Combines data into `data/processed/`.  
- Commits the latest dataset back to the repo.  

--

## ⚖️ Responsible Use
- Respect Amazon & eBay Terms of Service.  
- Add random delays and avoid heavy scraping.  
- Do not collect personal or sensitive data.  

--

## 🔮 Future Enhancements
- Price trend dashboards (e.g., Streamlit/Power BI).  
- Alerts for price drops.  
- More marketplaces (Walmart, BestBuy).  
- Historical database (DuckDB/SQLite).  
