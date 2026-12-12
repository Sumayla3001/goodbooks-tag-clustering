"""Book x tag feature matrix."""
import numpy as np
import pandas as pd


def filter_tags(content: pd.DataFrame, min_books: int) -> pd.DataFrame:
    """Keep only tags used by at least `min_books` distinct books."""
    book_counts = content.groupby("tag_name")["goodreads_book_id"].nunique()
    keep = book_counts[book_counts >= min_books].index
    return content[content["tag_name"].isin(keep)]


def build_matrix(content: pd.DataFrame, min_books: int = 100) -> pd.DataFrame:
    """Book x tag matrix of log-scaled counts (rows: books, columns: tags)."""
    filtered = filter_tags(content, min_books)
    matrix = filtered.pivot_table(
        index="goodreads_book_id",
        columns="tag_name",
        values="count",
        fill_value=0,
    )
    return np.log1p(matrix)
