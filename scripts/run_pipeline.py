#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from customer_value.cleaning import clean_transactions
from customer_value.cohort import cohort_retention
from customer_value.io import read_transactions
from customer_value.eda import business_eda
from customer_value.reporting import dataset_summary, save_json
from customer_value.rfm import add_rfm_scores, build_rfm
from customer_value.segmentation import clustering_stability, fit_kmeans_segments, segment_profiles
from customer_value.sql_mart import build_sqlite_mart
from customer_value.statistics import validate_segment_separation
from customer_value.visualization import plot_cohort_retention, plot_segment_profiles


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--sheet", default=None)
    args = parser.parse_args()

    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)

    raw = read_transactions(args.input, sheet_name=args.sheet)
    tx = clean_transactions(raw)
    tx.to_csv(out / "clean_transactions.csv", index=False)

    mart = build_sqlite_mart(tx, out / "customer_analytics.sqlite")
    mart.to_csv(out / "customer_mart.csv", index=False)

    rfm = add_rfm_scores(build_rfm(tx))
    result = fit_kmeans_segments(rfm)
    stability = clustering_stability(rfm, result.selected_k)
    profiles = segment_profiles(result.customers)
    stats = validate_segment_separation(result.customers)
    _, retention = cohort_retention(tx)

    result.customers.to_csv(out / "customer_segments.csv", index=False)
    result.diagnostics.to_csv(out / "cluster_diagnostics.csv", index=False)
    profiles.to_csv(out / "segment_profiles.csv", index=False)
    stats.to_csv(out / "segment_anova.csv", index=False)
    retention.to_csv(out / "cohort_retention.csv")

    plot_segment_profiles(result.customers, out / "segment_profiles.png")
    plot_cohort_retention(retention, out / "cohort_retention.png")

    summary = dataset_summary(tx)
    summary["eda"] = business_eda(tx)
    summary["segmentation"] = {
        "selected_k": result.selected_k,
        "silhouette": result.silhouette,
        "calinski_harabasz": result.calinski_harabasz,
        "davies_bouldin": result.davies_bouldin,
        **stability,
    }
    save_json(summary, out / "summary.json")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
