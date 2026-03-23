from customer_value.cleaning import clean_transactions
from customer_value.sql_mart import build_sqlite_mart


def test_sql_mart_builds_customer_aggregates(raw_transactions, tmp_path):
    tx = clean_transactions(raw_transactions)
    mart = build_sqlite_mart(tx, tmp_path / "mart.sqlite")
    row = mart.loc[mart.customer_id == "1"].iloc[0]
    assert row.orders == 2
    assert row.revenue == 32
