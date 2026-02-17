from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import f_oneway


def eta_squared(values: pd.Series, groups: pd.Series) -> float:
    frame = pd.DataFrame({"value": values.astype(float), "group": groups}).dropna()
    grand = frame["value"].mean()
    ss_total = ((frame["value"] - grand) ** 2).sum()
    ss_between = sum(
        len(g) * (g["value"].mean() - grand) ** 2
        for _, g in frame.groupby("group")
    )
    return float(ss_between / ss_total) if ss_total > 0 else 0.0


def validate_segment_separation(segmented_rfm: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for feature in ["recency", "frequency", "monetary"]:
        samples = [g[feature].astype(float).to_numpy() for _, g in segmented_rfm.groupby("segment")]
        if len(samples) < 2:
            f_stat, p_value = np.nan, np.nan
        else:
            f_stat, p_value = f_oneway(*samples)
        rows.append(
            {
                "feature": feature,
                "f_statistic": float(f_stat),
                "p_value": float(p_value),
                "eta_squared": eta_squared(segmented_rfm[feature], segmented_rfm["segment"]),
            }
        )
    return pd.DataFrame(rows)
