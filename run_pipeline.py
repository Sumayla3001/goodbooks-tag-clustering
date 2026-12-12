"""Run the full tag-based clustering pipeline from raw data to cluster summary."""
import json

import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import davies_bouldin_score, silhouette_score

from src.clustering import reduce_dimensions
from src.config import (
    DATA_PROCESSED,
    K_FINAL,
    MIN_BOOKS_PER_TAG,
    MODELS_DIR,
    RANDOM_STATE,
    REPORTS_DIR,
    SVD_COMPONENTS,
)
from src.data import load_raw
from src.evaluation import cluster_summary
from src.features import build_matrix
from src.preprocess import build_content, clean_book_tags


def main():
    books, book_tags, tags = load_raw()

    content = build_content(clean_book_tags(book_tags), tags)
    content.to_pickle(DATA_PROCESSED / "content_tags.pkl")

    matrix_log = build_matrix(content, MIN_BOOKS_PER_TAG)
    matrix_log.to_pickle(DATA_PROCESSED / "book_tag_matrix.pkl")

    X_reduced, svd = reduce_dimensions(matrix_log.values, SVD_COMPONENTS, RANDOM_STATE)
    np.save(DATA_PROCESSED / "X_reduced.npy", X_reduced)

    model = KMeans(n_clusters=K_FINAL, random_state=RANDOM_STATE, n_init=10)
    labels = model.fit_predict(X_reduced)
    np.save(MODELS_DIR / "kmeans_labels.npy", labels)

    summary = cluster_summary(matrix_log, labels, books)
    summary.to_csv(REPORTS_DIR / "cluster_summary.csv", index=False)

    metrics = {
        "books": int(matrix_log.shape[0]),
        "tags": int(matrix_log.shape[1]),
        "svd_variance_explained": round(float(svd.explained_variance_ratio_.sum()), 3),
        "k": K_FINAL,
        "silhouette_sampled": round(float(
            silhouette_score(X_reduced, labels, sample_size=5000, random_state=RANDOM_STATE)
        ), 3),
        "davies_bouldin": round(float(davies_bouldin_score(X_reduced, labels)), 3),
    }
    with open(REPORTS_DIR / "metrics.json", "w") as f:
        json.dump(metrics, f, indent=2)

    print(json.dumps(metrics, indent=2))
    print(summary[["cluster", "n_books", "top_tags"]].to_string(index=False))


if __name__ == "__main__":
    main()
