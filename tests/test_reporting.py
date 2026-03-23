from customer_value.cleaning import clean_transactions
from customer_value.reporting import dataset_summary


def test_dataset_summary_counts_entities(raw_transactions):
    tx = clean_transactions(raw_transactions)
    summary = dataset_summary(tx)
    assert summary["customers"] == tx.customer_id.nunique()
    assert summary["invoices"] == tx.invoice_no.nunique()
    assert summary["revenue"] > 0
