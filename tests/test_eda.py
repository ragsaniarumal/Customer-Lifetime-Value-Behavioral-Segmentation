from customer_value.cleaning import clean_transactions
from customer_value.eda import business_eda


def test_business_eda_returns_concentration_and_repeat_rate(raw_transactions):
    tx = clean_transactions(raw_transactions)
    out = business_eda(tx)
    assert 0 <= out["repeat_customer_rate"] <= 1
    assert 0 <= out["top_20pct_customer_revenue_share"] <= 1
    assert out["invoices"] == tx.invoice_no.nunique()
