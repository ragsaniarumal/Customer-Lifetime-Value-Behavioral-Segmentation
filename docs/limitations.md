# Limitations

- RFM summarizes purchasing behavior but does not capture product affinity, channel behavior, demographics, or causal response to marketing.
- K-Means assumes roughly spherical structure in standardized feature space; segment labels are descriptive rather than ground truth.
- ANOVA tests separation induced by the clustering solution. Statistical significance alone does not establish business usefulness.
- BG/NBD and Gamma-Gamma rely on non-contractual repeat-purchase assumptions that may not fit every retail business.
- Return/cancellation handling materially changes customer monetary values; the default analytical path excludes cancellations and non-positive line items.
- Published benchmarks use their own preprocessing and time splits. A numeric match should not be expected without reproducing those choices exactly.
