WITH customer_months AS (
    SELECT DISTINCT
        customer_id,
        substr(invoice_date, 1, 7) AS order_month
    FROM transactions
),
first_month AS (
    SELECT customer_id, MIN(order_month) AS cohort_month
    FROM customer_months
    GROUP BY customer_id
)
SELECT
    f.cohort_month,
    c.order_month,
    COUNT(DISTINCT c.customer_id) AS active_customers
FROM customer_months c
JOIN first_month f USING (customer_id)
GROUP BY f.cohort_month, c.order_month
ORDER BY f.cohort_month, c.order_month;
