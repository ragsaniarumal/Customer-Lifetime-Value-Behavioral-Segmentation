from __future__ import annotations

import pandas as pd


def cohort_retention(transactions: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return long cohort counts and a cohort-index retention matrix."""
    tx = transactions.copy()
    tx["invoice_date"] = pd.to_datetime(tx["invoice_date"])
    tx["order_month"] = tx["invoice_date"].dt.to_period("M")
    first = tx.groupby("customer_id")["order_month"].min().rename("cohort_month")
    tx = tx.join(first, on="customer_id")
    tx["cohort_index"] = (
        (tx["order_month"].dt.year - tx["cohort_month"].dt.year) * 12
        + (tx["order_month"].dt.month - tx["cohort_month"].dt.month)
        + 1
    )
    counts = (
        tx.groupby(["cohort_month", "cohort_index"])["customer_id"]
        .nunique()
        .rename("customers")
        .reset_index()
    )
    matrix = counts.pivot(index="cohort_month", columns="cohort_index", values="customers")
    base = matrix[1]
    retention = matrix.divide(base, axis=0)
    return counts, retention
