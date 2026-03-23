from __future__ import annotations

import numpy as np
import pandas as pd


def business_eda(transactions: pd.DataFrame) -> dict[str, float | int | str]:
    tx = transactions.copy()
    tx["invoice_date"] = pd.to_datetime(tx["invoice_date"])
    customer_revenue = tx.groupby("customer_id")["revenue"].sum().sort_values(ascending=False)
    customer_orders = tx.groupby("customer_id")["invoice_no"].nunique()
    n_customers = int(customer_revenue.size)
    top_n = max(1, int(np.ceil(0.20 * n_customers)))
    total_revenue = float(customer_revenue.sum())
    repeat_rate = float((customer_orders > 1).mean()) if n_customers else 0.0
    top20_share = float(customer_revenue.iloc[:top_n].sum() / total_revenue) if total_revenue else 0.0
    return {
        "customers": n_customers,
        "transactions": int(len(tx)),
        "invoices": int(tx["invoice_no"].nunique()),
        "repeat_customer_rate": repeat_rate,
        "top_20pct_customer_revenue_share": top20_share,
        "median_order_value": float(tx.groupby("invoice_no")["revenue"].sum().median()),
        "mean_order_value": float(tx.groupby("invoice_no")["revenue"].sum().mean()),
        "monthly_active_customers_peak": int(
            tx.assign(month=tx["invoice_date"].dt.to_period("M"))
            .groupby("month")["customer_id"]
            .nunique()
            .max()
        ),
    }
