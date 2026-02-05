from __future__ import annotations

import pandas as pd


def build_rfm(transactions: pd.DataFrame, reference_date: pd.Timestamp | None = None) -> pd.DataFrame:
    tx = transactions.copy()
    tx["invoice_date"] = pd.to_datetime(tx["invoice_date"])
    if reference_date is None:
        reference_date = tx["invoice_date"].max().normalize() + pd.Timedelta(days=1)
    invoice = (
        tx.groupby(["customer_id", "invoice_no"], as_index=False)
        .agg(invoice_date=("invoice_date", "min"), revenue=("revenue", "sum"))
    )
    rfm = (
        invoice.groupby("customer_id")
        .agg(
            last_purchase=("invoice_date", "max"),
            frequency=("invoice_no", "nunique"),
            monetary=("revenue", "sum"),
        )
        .reset_index()
    )
    rfm["recency"] = (reference_date - rfm["last_purchase"].dt.normalize()).dt.days
    return rfm[["customer_id", "recency", "frequency", "monetary", "last_purchase"]]


def add_rfm_scores(rfm: pd.DataFrame, bins: int = 5) -> pd.DataFrame:
    out = rfm.copy()
    q = min(bins, max(2, len(out)))
    # Lower recency is better; higher frequency/monetary is better.
    out["r_score"] = pd.qcut(out["recency"].rank(method="first"), q=q, labels=False) + 1
    out["r_score"] = q + 1 - out["r_score"]
    out["f_score"] = pd.qcut(out["frequency"].rank(method="first"), q=q, labels=False) + 1
    out["m_score"] = pd.qcut(out["monetary"].rank(method="first"), q=q, labels=False) + 1
    out["rfm_score"] = out[["r_score", "f_score", "m_score"]].astype(int).astype(str).agg("".join, axis=1)
    return out
