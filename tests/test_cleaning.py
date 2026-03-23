from customer_value.cleaning import clean_transactions


def test_cleaning_removes_cancellations_and_nonpositive_rows(raw_transactions):
    out = clean_transactions(raw_transactions)
    assert not out["invoice_no"].str.startswith("C").any()
    assert (out["quantity"] > 0).all()
    assert (out["unit_price"] > 0).all()
    assert "revenue" in out.columns
    assert out.loc[out["invoice_no"] == "1001", "revenue"].sum() == 20
