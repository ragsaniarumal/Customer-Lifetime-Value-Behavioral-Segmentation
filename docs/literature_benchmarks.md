# Published reference benchmarks

This project separates **published reference metrics** from **locally generated metrics**.

## Dataset scale

UCI Online Retail II contains 1,067,371 original transaction rows covering December 2009 to December 2011.

## RFM segmentation reference

Hassan (2026), *Customer Segmentation Analytics in Retail: An Empirical Study Using K-Means Clustering, UMAP, and BG/NBD Lifetime Value Modelling* (SSRN 6836558), reports on a prepared subset:

- 136,571 transactions and 3,800 customers
- K = 4
- silhouette = 0.4767
- Calinski-Harabasz = 1,987
- 20-seed ARI = 0.997
- ANOVA eta-squared = 0.7581 to 0.9176, all p < 0.001
- mean predicted 12-month CLV: £441 for Loyal Premium vs £3 for Dormant/At-Risk

This is a preprint reference, not a reproduced result in this repository.

## Probabilistic CLV reference

*A Two-Stage Hurdle Gradient-Boosting Framework for Zero-Inflated Customer Lifetime Value Prediction and Segmentation*, Applied Sciences (2026), evaluates UCI Online Retail II and reports:

- 4,026 customers
- 62.5% zero-spending rate in the prediction window
- BG/NBD + Gamma-Gamma: R² = 0.395, MAE = 391.08, RMSE = 1455.88
- two-stage CatBoost: R² = 0.522

These values are only comparison targets. Reproduction requires matching the paper's exact observation/prediction windows and preprocessing.
