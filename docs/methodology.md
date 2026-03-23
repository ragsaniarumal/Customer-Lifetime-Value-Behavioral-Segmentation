# Methodology

## 1. Transaction preparation

The project standardizes the Online Retail II schema, removes rows without customer IDs, excludes cancellation invoices, filters non-positive quantity or unit price, parses invoice timestamps, and calculates line revenue.

## 2. SQL customer mart

The analytical mart aggregates line items to invoices and invoices to customers. It exposes order count, item volume, total revenue, average order value, and first/last purchase dates.

## 3. Cohort analysis

Each customer is assigned to the month of their first observed purchase. Monthly retention is computed as the fraction of the original cohort active in each subsequent month.

## 4. RFM analysis

- **Recency:** days since last purchase relative to the analysis date.
- **Frequency:** distinct completed invoices.
- **Monetary:** total observed revenue.

RFM quintile scores are included for interpretable customer profiling, while continuous transformed RFM features are used for clustering.

## 5. Probabilistic CLV

The optional CLV stage uses BG/NBD for repeat-purchase frequency and Gamma-Gamma for conditional order value. Line items are first aggregated to invoice-level spend. The model returns expected future purchases, expected average order value, and discounted CLV.

For honest benchmarking, local outputs are kept separate from published reference metrics.

## 6. Exploratory and business analysis

The reporting layer measures order-value distribution, repeat-customer rate, monthly active customers, and customer revenue concentration. These summaries complement model metrics with interpretable business context.
