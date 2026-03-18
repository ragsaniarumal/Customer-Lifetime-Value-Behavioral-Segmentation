#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--summary", required=True)
    parser.add_argument("--references", default="experiments/published_benchmarks.json")
    args = parser.parse_args()
    local = json.loads(Path(args.summary).read_text())
    refs = json.loads(Path(args.references).read_text())
    seg = local.get("segmentation", {})
    ref = refs["hassan_2026_segmentation_preprint"]
    print("Metric                     local          published reference")
    print(f"silhouette                 {seg.get('silhouette', float('nan')):>8.4f}       {ref['silhouette']:.4f}")
    print(f"mean ARI                   {seg.get('mean_ari', float('nan')):>8.4f}       {ref['ari_20_seed']:.4f}")
    print("\nReference values are external benchmarks, not local results.")


if __name__ == "__main__":
    main()
