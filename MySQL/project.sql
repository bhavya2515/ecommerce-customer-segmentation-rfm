USE ecommerce_db;

DESCRIBE rfm_table;

DESCRIBE transactions;

SELECT COUNT(*) FROM transactions WHERE customer_id IS NULL OR customer_id = '';

SELECT COUNT(*) AS total_rows, COUNT(DISTINCT customer_id) AS unique_customers FROM rfm_table;

SELECT COUNT(*), SUM(totalprice) FROM transactions;

SELECT COUNT(*) FROM transactions WHERE customer_id IS NULL OR customer_id = '';
SELECT COUNT(*), COUNT(DISTINCT customer_id) FROM rfm_table;

SELECT COUNT(*), SUM(totalprice) FROM transactions;

SELECT COUNT(*) FROM transactions t
LEFT JOIN rfm_table r ON t.customer_id = r.customer_id
WHERE r.customer_id IS NULL;

SELECT segment, COUNT(*) FROM rfm_table GROUP BY segment;

USE ecommerce_db;

DESCRIBE transactions;
DESCRIBE rfm_table;

USE ecommerce_db;

SELECT ROUND(SUM(totalprice),2)    AS revenue,
       COUNT(DISTINCT invoice)     AS orders,
       COUNT(DISTINCT customer_id) AS customers
FROM transactions
WHERE customer_id IS NOT NULL;

SELECT r.segment,
       COUNT(DISTINCT r.customer_id) AS customers,
       ROUND(SUM(t.totalprice),2)    AS revenue
FROM rfm_table r
JOIN transactions t ON t.customer_id = r.customer_id
GROUP BY r.segment
ORDER BY revenue DESC;

SELECT ROUND(SUM(totalprice),2) AS france_revenue
FROM transactions
WHERE customer_id IS NOT NULL AND country = 'France';

SELECT ROUND(SUM(totalprice),2) AS q1_revenue
FROM transactions
WHERE customer_id IS NOT NULL
  AND invoicedate >= '2011-01-01' AND invoicedate < '2011-04-01';
  
SELECT country,
       ROUND(SUM(totalprice),2) AS revenue,
       ROUND(100*SUM(totalprice)/8887226.89,1) AS share_pct
FROM transactions
WHERE customer_id IS NOT NULL
GROUP BY country
ORDER BY revenue DESC
LIMIT 5;

SELECT country,
       ROUND(SUM(totalprice),2) AS revenue,
       ROUND(100*SUM(totalprice)/8887226.89,1) AS share_pct
FROM transactions
WHERE customer_id IS NOT NULL
GROUP BY country
ORDER BY revenue DESC
LIMIT 5;