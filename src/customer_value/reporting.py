from __future__ import annotations

import json
from pathlib import Path
import pandas as pd


def save_json(payload: dict, path: str | Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, default=str) + "\n", encoding="utf-8")


def dataset_summary(transactions: pd.DataFrame) -> dict:
    tx = transactions.copy()
    tx["invoice_date"] = pd.to_datetime(tx["invoice_date"])
    return {
        "rows": int(len(tx)),
        "customers": int(tx["customer_id"].nunique()),
        "invoices": int(tx["invoice_no"].nunique()),
        "revenue": float(tx["revenue"].sum()),
        "start": tx["invoice_date"].min().isoformat(),
        "end": tx["invoice_date"].max().isoformat(),
    }
