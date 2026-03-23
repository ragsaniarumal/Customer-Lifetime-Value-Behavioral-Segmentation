from customer_value.segmentation import clustering_stability, fit_kmeans_segments


def test_segmentation_returns_valid_metrics(segmented_rfm):
    result = fit_kmeans_segments(segmented_rfm, k_values=[2, 3])
    assert result.selected_k in {2, 3}
    assert -1 <= result.silhouette <= 1
    assert result.calinski_harabasz > 0
    assert result.davies_bouldin >= 0
    stability = clustering_stability(segmented_rfm, k=result.selected_k, seeds=range(4))
    assert 0 <= stability["mean_ari"] <= 1
