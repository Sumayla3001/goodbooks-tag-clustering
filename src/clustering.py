"""Dimensionality reduction and K-Means model selection."""
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import TruncatedSVD
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import normalize


def reduce_dimensions(matrix_values: np.ndarray, n_components: int = 50, random_state: int = 42):
    """Row-normalize the book x tag matrix, then reduce it with truncated SVD."""
    X = normalize(matrix_values)
    svd = TruncatedSVD(n_components=n_components, random_state=random_state)
    X_reduced = svd.fit_transform(X)
    return X_reduced, svd


def kmeans_sweep(X: np.ndarray, k_values, random_state: int = 42, sample_size: int = 5000) -> pd.DataFrame:
    """Inertia and sampled silhouette score for each k."""
    rows = []
    for k in k_values:
        km = KMeans(n_clusters=k, random_state=random_state, n_init=10)
        labels = km.fit_predict(X)
        sil = silhouette_score(
            X, labels, sample_size=min(sample_size, len(X)), random_state=random_state
        )
        rows.append({"k": k, "inertia": km.inertia_, "silhouette": sil})
    return pd.DataFrame(rows)
