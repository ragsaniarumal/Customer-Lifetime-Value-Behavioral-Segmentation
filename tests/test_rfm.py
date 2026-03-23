from customer_value.cleaning import clean_transactions
from customer_value.rfm import add_rfm_scores, build_rfm


def test_rfm_aggregates_distinct_invoices(raw_transactions):
    tx = clean_transactions(raw_transactions)
    rfm = build_rfm(tx)
    row = rfm.loc[rfm.customer_id == "1"].iloc[0]
    assert row.frequency == 2
    assert row.monetary == 32
    scored = add_rfm_scores(rfm, bins=3)
    assert {"r_score", "f_score", "m_score", "rfm_score"}.issubset(scored.columns)
