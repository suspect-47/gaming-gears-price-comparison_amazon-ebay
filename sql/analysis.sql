
-- Example SQL assuming a combined table named products (see README for DuckDB/SQLite commands)
-- Schema (suggested): title TEXT, price DOUBLE, rating DOUBLE, marketplace TEXT, category TEXT, url TEXT, reviews_count INT, seller TEXT, sku TEXT, scraped_at TIMESTAMP

-- 1) Marketplace price stats
SELECT marketplace,
       ROUND(AVG(price),2) AS avg_price,
       ROUND(MEDIAN(price),2) AS median_price,
       MIN(price) AS min_price,
       MAX(price) AS max_price,
       COUNT(*) AS n
FROM products
GROUP BY marketplace
ORDER BY avg_price;

-- 2) Top rated
SELECT title, marketplace, rating, price
FROM products
WHERE rating IS NOT NULL
ORDER BY rating DESC, price ASC
LIMIT 20;

-- 3) Head-to-head price deltas for identical titles
WITH ap AS (
  SELECT title, MIN(price) AS amazon_price
  FROM products
  WHERE marketplace = 'amazon'
  GROUP BY title
),
eb AS (
  SELECT title, MIN(price) AS ebay_price
  FROM products
  WHERE marketplace = 'ebay'
  GROUP BY title
)
SELECT ap.title,
       ap.amazon_price,
       eb.ebay_price,
       (ap.amazon_price - eb.ebay_price) AS delta
FROM ap JOIN eb USING(title)
ORDER BY ABS(delta) DESC
LIMIT 50;
