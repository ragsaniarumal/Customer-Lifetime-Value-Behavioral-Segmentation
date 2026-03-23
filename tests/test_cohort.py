from customer_value.cleaning import clean_transactions
from customer_value.cohort import cohort_retention


def test_cohort_retention_starts_at_one(raw_transactions):
    tx = clean_transactions(raw_transactions)
    _, retention = cohort_retention(tx)
    assert (retention[1].dropna() == 1.0).all()
