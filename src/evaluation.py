"""Cluster profiling: top tags and example titles per cluster."""
import re

import pandas as pd


def clean_title(title) -> str:
    """Remove non-breaking spaces and trailing series info such as '(Twilight, #1)'."""
    title = str(title).replace("\xa0", " ")
    return re.sub(r"\s*\(.*?\)\s*$", "", title).strip()


def cluster_summary(matrix_log: pd.DataFrame, labels, books: pd.DataFrame,
                    n_tags: int = 10, n_examples: int = 3) -> pd.DataFrame:
    """One row per cluster: size, top tags by mean log-count, and most-rated example titles."""
    lookup = (
        books.drop_duplicates("goodreads_book_id")
        .set_index("goodreads_book_id")[["title", "ratings_count"]]
    )
    ids = pd.Index(matrix_log.index)
    rows = []
    for c in sorted(set(labels)):
        mask = labels == c
        top_tags = (
            matrix_log.loc[mask].mean().sort_values(ascending=False).head(n_tags).index.tolist()
        )
        members = lookup.reindex(ids[mask]).dropna(subset=["title"])
        examples = (
            members.sort_values("ratings_count", ascending=False)["title"]
            .head(n_examples)
            .map(clean_title)
            .tolist()
        )
        rows.append({
            "cluster": int(c),
            "n_books": int(mask.sum()),
            "top_tags": ", ".join(top_tags),
            "example_titles": " | ".join(examples),
        })
    return pd.DataFrame(rows)
