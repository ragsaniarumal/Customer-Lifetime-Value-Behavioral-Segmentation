# Customer Lifetime Value & Behavioral Segmentation

A reproducible retail-analytics project for turning transaction data into customer-level behavioral features, retention cohorts, RFM segments, and probabilistic customer lifetime value estimates.

The main dataset is **UCI Online Retail II**, a two-year UK retail transaction dataset containing **1,067,371 rows**. Raw third-party data is not committed to this repository.

## Core workflow

```text
raw transactions
      |
      v
cleaning + cancellation handling
      |
      +--> SQLite customer mart
      |
      +--> cohort retention
      |
      +--> RFM features --> K-Means segmentation --> statistical validation
      |
      +--> BG/NBD + Gamma-Gamma CLV (optional)
```

## Quick start

```bash
python -m pip install -e ".[dev]"
pytest
python scripts/make_smoke_data.py --output data/processed/smoke_transactions.csv
python scripts/run_pipeline.py --input data/processed/smoke_transactions.csv --output reports/smoke
```

For probabilistic CLV modeling:

```bash
python -m pip install -e ".[clv]"
```

The smoke dataset is deterministic and exists only to validate the pipeline. Its metrics are not reported as results on UCI Online Retail II.

## Dataset

Chen, D. (2012). **Online Retail II**. UCI Machine Learning Repository. DOI: `10.24432/C5CG6D`.

Official dataset page: `https://archive.ics.uci.edu/dataset/502/online+retail+ii`

## Data preparation and SQL mart

The cleaning stage removes missing customer IDs, cancellations, non-positive quantities/prices, standardizes timestamps, and derives line revenue. A SQLite analytical mart aggregates invoice-level activity into customer-level order count, revenue, first/last purchase, item volume, and average order value.

## Behavioral analytics

The pipeline computes:

- RFM features and quintile scores
- monthly acquisition cohorts and retention matrices
- repeat-purchase and revenue concentration summaries
- customer-level tables suitable for segmentation and CLV modeling

## Segmentation validation

Continuous RFM features are log-transformed and standardized before K-Means clustering. Candidate values of `k` are compared using **silhouette**, **Calinski-Harabasz**, and **Davies-Bouldin** metrics. A multi-seed **Adjusted Rand Index (ARI)** check measures clustering stability. Segment separation is additionally summarized with **ANOVA and eta-squared effect sizes**.

## Customer lifetime value

An optional `lifetimes` implementation fits **BG/NBD + Gamma-Gamma** to non-contractual repeat-purchase behavior and produces expected purchases, expected order value, and discounted CLV. Local results can be compared with published Online Retail II references stored in `experiments/published_benchmarks.json`.

Published metrics are labeled as references and are never presented as locally reproduced scores unless the same preprocessing and split are actually rerun.

## Run on UCI Online Retail II

```bash
python scripts/download_uci.py --output-dir data/raw
python scripts/run_pipeline.py \
  --input data/raw/online_retail_II.xlsx \
  --output reports/uci_run
```

The Excel workbook contains multiple periods/sheets in some distributions. If you want to reproduce a particular paper, use the same sheet/date window and preprocessing described by that paper rather than assuming every published metric is directly comparable.

## Outputs

A pipeline run writes cleaned transactions, a SQLite customer mart, RFM/customer segments, cluster diagnostics, ANOVA/effect-size results, cohort retention, segment profiles, and a compact JSON summary.

## Repository layout

```text
.
├── configs/
├── data/
├── docs/
├── experiments/
├── notebooks/
├── scripts/
├── sql/
├── src/customer_value/
└── tests/
```

## Reproducibility

Automated tests use small local fixtures and require no external dataset. The smoke generator is deterministic with seed 42. Full-data scores are written only when the official UCI file is supplied and are kept separate from published reference metrics.

## Limitations

See `docs/limitations.md` for modeling assumptions, cancellation handling, clustering caveats, and comparability limits for published benchmarks.

## EDA and visualization

The project reports customer/order counts, repeat-purchase rate, order-value summaries, monthly active customers, and top-20% customer revenue concentration. Pipeline runs also export a cohort-retention heatmap and segment-profile chart for exploratory analysis.
