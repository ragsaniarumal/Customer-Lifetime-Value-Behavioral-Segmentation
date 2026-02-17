from __future__ import annotations

from dataclasses import dataclass
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, calinski_harabasz_score, davies_bouldin_score, silhouette_score
from sklearn.preprocessing import StandardScaler

FEATURES = ["recency", "frequency", "monetary"]


@dataclass
class SegmentationResult:
    customers: pd.DataFrame
    diagnostics: pd.DataFrame
    selected_k: int
    silhouette: float
    calinski_harabasz: float
    davies_bouldin: float


def _matrix(rfm: pd.DataFrame) -> tuple[np.ndarray, StandardScaler]:
    x = rfm[FEATURES].astype(float).copy()
    x["recency"] = np.log1p(x["recency"].clip(lower=0))
    x["frequency"] = np.log1p(x["frequency"].clip(lower=0))
    x["monetary"] = np.log1p(x["monetary"].clip(lower=0))
    scaler = StandardScaler()
    return scaler.fit_transform(x), scaler


def fit_kmeans_segments(rfm: pd.DataFrame, k_values=range(2, 7), random_state: int = 42) -> SegmentationResult:
    if len(rfm) < 4:
        raise ValueError("At least four customers are required for segmentation")
    x, _ = _matrix(rfm)
    rows: list[dict] = []
    fitted: dict[int, KMeans] = {}
    for k in k_values:
        if k >= len(rfm):
            continue
        model = KMeans(n_clusters=k, n_init=20, random_state=random_state)
        labels = model.fit_predict(x)
        fitted[k] = model
        rows.append(
            {
                "k": k,
                "silhouette": silhouette_score(x, labels),
                "calinski_harabasz": calinski_harabasz_score(x, labels),
                "davies_bouldin": davies_bouldin_score(x, labels),
                "inertia": model.inertia_,
            }
        )
    diagnostics = pd.DataFrame(rows).sort_values("k").reset_index(drop=True)
    if diagnostics.empty:
        raise ValueError("No valid k values")
    best_row = diagnostics.sort_values(["silhouette", "calinski_harabasz"], ascending=[False, False]).iloc[0]
    best_k = int(best_row["k"])
    labels = fitted[best_k].labels_
    customers = rfm.copy()
    customers["segment"] = labels.astype(int)
    return SegmentationResult(
        customers=customers,
        diagnostics=diagnostics,
        selected_k=best_k,
        silhouette=float(best_row["silhouette"]),
        calinski_harabasz=float(best_row["calinski_harabasz"]),
        davies_bouldin=float(best_row["davies_bouldin"]),
    )


def clustering_stability(rfm: pd.DataFrame, k: int, seeds=range(20)) -> dict[str, float]:
    x, _ = _matrix(rfm)
    label_sets = []
    for seed in seeds:
        label_sets.append(KMeans(n_clusters=k, n_init=20, random_state=int(seed)).fit_predict(x))
    scores = []
    for i in range(len(label_sets)):
        for j in range(i + 1, len(label_sets)):
            scores.append(adjusted_rand_score(label_sets[i], label_sets[j]))
    return {
        "mean_ari": float(np.mean(scores)) if scores else 1.0,
        "min_ari": float(np.min(scores)) if scores else 1.0,
        "comparisons": len(scores),
    }


def segment_profiles(segmented_rfm: pd.DataFrame) -> pd.DataFrame:
    return (
        segmented_rfm.groupby("segment")
        .agg(
            customers=("customer_id", "nunique"),
            median_recency=("recency", "median"),
            median_frequency=("frequency", "median"),
            median_monetary=("monetary", "median"),
            mean_monetary=("monetary", "mean"),
        )
        .sort_values("mean_monetary", ascending=False)
        .reset_index()
    )
