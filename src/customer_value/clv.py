from __future__ import annotations

from dataclasses import dataclass
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


@dataclass
class CLVResult:
    customers: pd.DataFrame
    metrics: dict[str, float] | None


def _require_lifetimes():
    try:
        from lifetimes import BetaGeoFitter, GammaGammaFitter
        from lifetimes.utils import summary_data_from_transaction_data
    except ImportError as exc:
        raise ImportError(
            "Probabilistic CLV requires the optional 'lifetimes' dependency. "
            "Install with: python -m pip install -e '.[clv]'"
        ) from exc
    return BetaGeoFitter, GammaGammaFitter, summary_data_from_transaction_data


def fit_bgnbd_gamma_gamma(
    transactions: pd.DataFrame,
    observation_end: pd.Timestamp | None = None,
    months: int = 12,
    discount_rate: float = 0.01,
) -> CLVResult:
    """Fit BG/NBD purchase frequency + Gamma-Gamma monetary value models.

    The implementation aggregates line items to invoice-level spend before fitting.
    Customers with no repeat purchases can still receive expected purchase counts,
    while Gamma-Gamma is fit on eligible repeat purchasers with positive monetary value.
    """
    BetaGeoFitter, GammaGammaFitter, summary_data_from_transaction_data = _require_lifetimes()
    tx = transactions.copy()
    tx["invoice_date"] = pd.to_datetime(tx["invoice_date"])
    invoice = (
        tx.groupby(["customer_id", "invoice_no"], as_index=False)
        .agg(invoice_date=("invoice_date", "min"), revenue=("revenue", "sum"))
    )
    if observation_end is None:
        observation_end = invoice["invoice_date"].max()

    summary = summary_data_from_transaction_data(
        invoice,
        customer_id_col="customer_id",
        datetime_col="invoice_date",
        monetary_value_col="revenue",
        observation_period_end=observation_end,
        freq="D",
    )
    bgf = BetaGeoFitter(penalizer_coef=0.01)
    bgf.fit(summary["frequency"], summary["recency"], summary["T"])

    eligible = summary[(summary["frequency"] > 0) & (summary["monetary_value"] > 0)].copy()
    ggf = GammaGammaFitter(penalizer_coef=0.01)
    ggf.fit(eligible["frequency"], eligible["monetary_value"])

    horizon_days = int(round(months * 30.4375))
    summary["expected_purchases"] = bgf.conditional_expected_number_of_purchases_up_to_time(
        horizon_days, summary["frequency"], summary["recency"], summary["T"]
    )
    summary["expected_avg_order_value"] = summary["monetary_value"].where(summary["monetary_value"] > 0)
    summary.loc[eligible.index, "expected_avg_order_value"] = ggf.conditional_expected_average_profit(
        eligible["frequency"], eligible["monetary_value"]
    )
    fallback = float(invoice["revenue"].mean())
    summary["expected_avg_order_value"] = summary["expected_avg_order_value"].fillna(fallback)
    summary["clv"] = bgf.customer_lifetime_value(
        ggf,
        summary["frequency"],
        summary["recency"],
        summary["T"],
        summary["monetary_value"].clip(lower=0.01),
        time=months,
        discount_rate=discount_rate,
        freq="D",
    )
    out = summary.reset_index().rename(columns={summary.index.name or "index": "customer_id"})
    return CLVResult(customers=out, metrics=None)


def evaluate_clv_holdout(predicted: pd.DataFrame, actual_spend: pd.DataFrame) -> dict[str, float]:
    """Evaluate customer-level CLV predictions against observed holdout spend."""
    merged = predicted[["customer_id", "clv"]].merge(actual_spend, on="customer_id", how="left")
    merged["actual_spend"] = merged["actual_spend"].fillna(0.0)
    return {
        "r2": float(r2_score(merged["actual_spend"], merged["clv"])),
        "mae": float(mean_absolute_error(merged["actual_spend"], merged["clv"])),
        "rmse": float(mean_squared_error(merged["actual_spend"], merged["clv"]) ** 0.5),
        "customers": int(len(merged)),
    }
