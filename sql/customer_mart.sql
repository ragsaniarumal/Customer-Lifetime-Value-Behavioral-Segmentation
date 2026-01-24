WITH invoice_level AS (
    SELECT
        customer_id,
        invoice_no,
        MIN(invoice_date) AS invoice_date,
        SUM(revenue) AS invoice_revenue,
        SUM(quantity) AS items
    FROM transactions
    GROUP BY customer_id, invoice_no
),
customer_level AS (
    SELECT
        customer_id,
        MIN(invoice_date) AS first_purchase,
        MAX(invoice_date) AS last_purchase,
        COUNT(*) AS orders,
        SUM(items) AS items,
        SUM(invoice_revenue) AS revenue,
        AVG(invoice_revenue) AS avg_order_value
    FROM invoice_level
    GROUP BY customer_id
)
SELECT * FROM customer_level;
