# Evaluation metrics

## Segmentation quality

- **Silhouette coefficient:** cohesion versus separation; higher is better.
- **Calinski-Harabasz index:** between-cluster to within-cluster dispersion; higher is better.
- **Davies-Bouldin index:** average cluster similarity; lower is better.
- **Adjusted Rand Index (ARI):** agreement between clusterings after adjusting for chance. The project reports pairwise ARI across multiple K-Means seeds as a stability check.

## Statistical separation

For recency, frequency, and monetary value, the project reports one-way ANOVA and eta-squared effect size. A small p-value indicates that at least one segment mean differs; eta-squared reports the fraction of variance associated with the segment assignment.

These metrics describe segmentation structure. They do not prove that a segment definition is causal or that a marketing action will improve outcomes.
