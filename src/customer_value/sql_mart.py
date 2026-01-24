from __future__ import annotations

import sqlite3
from pathlib import Path
import pandas as pd


def build_sqlite_mart(transactions: pd.DataFrame, db_path: str | Path) -> pd.DataFrame:
    """Persist cleaned transactions and build a customer-level SQL mart."""
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as con:
        tx = transactions.copy()
        tx["invoice_date"] = pd.to_datetime(tx["invoice_date"]).dt.strftime("%Y-%m-%d %H:%M:%S")
        tx.to_sql("transactions", con, if_exists="replace", index=False)
        con.executescript(
            """
            DROP TABLE IF EXISTS customer_mart;
            CREATE TABLE customer_mart AS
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
            CREATE INDEX IF NOT EXISTS idx_transactions_customer ON transactions(customer_id);
            CREATE INDEX IF NOT EXISTS idx_transactions_invoice ON transactions(invoice_no);
            """
        )
        return pd.read_sql_query("SELECT * FROM customer_mart ORDER BY revenue DESC", con)
