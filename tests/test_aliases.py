import pandas as pd
from customer_value.cleaning import standardize_columns


def test_historical_uci_column_aliases():
    frame = pd.DataFrame({
        "Invoice": ["1"], "Quantity": [1], "InvoiceDate": ["2011-01-01"],
        "Price": [2.0], "Customer ID": [1]
    })
    out = standardize_columns(frame)
    assert {"invoice_no", "quantity", "invoice_date", "unit_price", "customer_id"}.issubset(out.columns)
