from customer_value.segmentation import fit_kmeans_segments
from customer_value.statistics import validate_segment_separation


def test_statistical_validation_returns_effect_sizes(segmented_rfm):
    result = fit_kmeans_segments(segmented_rfm, k_values=[2])
    stats = validate_segment_separation(result.customers)
    assert set(stats.feature) == {"recency", "frequency", "monetary"}
    assert stats.eta_squared.between(0, 1).all()
