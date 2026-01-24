from __future__ import annotations

import pandas as pd

ALIASES = {
    "Invoice": "invoice_no",
    "InvoiceNo": "invoice_no",
    "StockCode": "stock_code",
    "Description": "description",
    "Quantity": "quantity",
    "InvoiceDate": "invoice_date",
    "Price": "unit_price",
    "UnitPrice": "unit_price",
    "Customer ID": "customer_id",
    "CustomerID": "customer_id",
    "Country": "country",
}

REQUIRED = {"invoice_no", "quantity", "invoice_date", "unit_price", "customer_id"}


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Map common Online Retail II column variants to a stable schema."""
    out = df.rename(columns={c: ALIASES.get(c, c) for c in df.columns}).copy()
    missing = REQUIRED.difference(out.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return out


def clean_transactions(df: pd.DataFrame) -> pd.DataFrame:
    """Clean retail rows and construct transaction revenue.

    Rules follow the common non-contractual customer-value setup:
    - drop rows without a customer identifier;
    - remove cancelled invoices (invoice number starts with C);
    - require positive quantity and unit price;
    - coerce invoice timestamps;
    - derive line revenue = quantity * unit_price.
    """
    out = standardize_columns(df)
    out["invoice_no"] = out["invoice_no"].astype(str).str.strip()
    out["customer_id"] = out["customer_id"].astype("string").str.replace(r"\.0$", "", regex=True)
    out["invoice_date"] = pd.to_datetime(out["invoice_date"], errors="coerce")
    out["quantity"] = pd.to_numeric(out["quantity"], errors="coerce")
    out["unit_price"] = pd.to_numeric(out["unit_price"], errors="coerce")

    out = out.dropna(subset=["customer_id", "invoice_date", "quantity", "unit_price"])
    out = out[~out["invoice_no"].str.upper().str.startswith("C")]
    out = out[(out["quantity"] > 0) & (out["unit_price"] > 0)]
    out["revenue"] = out["quantity"] * out["unit_price"]

    keep = [
        c
        for c in [
            "invoice_no",
            "stock_code",
            "description",
            "quantity",
            "invoice_date",
            "unit_price",
            "customer_id",
            "country",
            "revenue",
        ]
        if c in out.columns
    ]
    return out[keep].sort_values("invoice_date").reset_index(drop=True)
