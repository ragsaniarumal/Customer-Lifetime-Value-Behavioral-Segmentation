import pandas as pd
import pytest


@pytest.fixture
def raw_transactions():
    return pd.DataFrame(
        {
            "InvoiceNo": ["1001", "1001", "1002", "C1003", "1004", "1005", "1006", "1007"],
            "StockCode": ["A", "B", "A", "A", "C", "D", "E", "F"],
            "Description": ["x"] * 8,
            "Quantity": [1, 2, 1, 1, -1, 3, 2, 1],
            "InvoiceDate": [
                "2011-01-01", "2011-01-01", "2011-02-01", "2011-02-05",
                "2011-03-01", "2011-03-15", "2011-04-01", "2011-04-20"
            ],
            "UnitPrice": [10, 5, 12, 8, 4, 7, 9, 11],
            "CustomerID": ["1", "1", "1", "2", "2", "3", "4", "5"],
            "Country": ["UK"] * 8,
        }
    )


@pytest.fixture
def segmented_rfm():
    return pd.DataFrame(
        {
            "customer_id": [str(i) for i in range(8)],
            "recency": [2, 4, 5, 7, 120, 140, 160, 190],
            "frequency": [12, 10, 9, 8, 2, 2, 1, 1],
            "monetary": [900, 850, 780, 700, 80, 70, 55, 40],
            "last_purchase": pd.to_datetime(["2011-12-01"] * 8),
        }
    )
