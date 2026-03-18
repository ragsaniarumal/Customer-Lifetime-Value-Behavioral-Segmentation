#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path
import numpy as np
import pandas as pd


def generate(seed: int = 42, customers: int = 120) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    start = pd.Timestamp("2010-01-01")
    profiles = [
        ("loyal", 0.35, 8, 90.0, 15),
        ("regular", 0.40, 4, 45.0, 60),
        ("at_risk", 0.25, 2, 25.0, 180),
    ]
    for cid in range(10000, 10000 + customers):
        u = rng.random()
        acc = 0.0
        for name, share, order_mean, value_mean, recency_base in profiles:
            acc += share
            if u <= acc:
                profile = (name, order_mean, value_mean, recency_base)
                break
        _, order_mean, value_mean, recency_base = profile
        orders = max(1, int(rng.poisson(order_mean)))
        anchor = pd.Timestamp("2011-12-01") - pd.Timedelta(days=int(max(1, rng.normal(recency_base, 15))))
        dates = sorted(anchor - pd.to_timedelta(rng.integers(0, 500, size=orders), unit="D"))
        for j, dt in enumerate(dates):
            invoice = f"{cid}{j:02d}"
            lines = int(rng.integers(1, 4))
            for line in range(lines):
                quantity = int(rng.integers(1, 5))
                unit_price = max(1.0, float(rng.gamma(shape=2.0, scale=value_mean / 4)))
                rows.append(
                    {
                        "InvoiceNo": invoice,
                        "StockCode": f"SKU{int(rng.integers(1, 80)):03d}",
                        "Description": "smoke item",
                        "Quantity": quantity,
                        "InvoiceDate": dt + pd.Timedelta(minutes=int(rng.integers(0, 900))),
                        "UnitPrice": round(unit_price, 2),
                        "CustomerID": str(cid),
                        "Country": "United Kingdom",
                    }
                )
    return pd.DataFrame(rows).sort_values("InvoiceDate").reset_index(drop=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--customers", type=int, default=120)
    args = parser.parse_args()
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    generate(customers=args.customers).to_csv(out, index=False)
    print(out)


if __name__ == "__main__":
    main()
