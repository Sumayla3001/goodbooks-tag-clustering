"""Cleaning of book-tag assignments and tag names."""
import pandas as pd

from .config import EXCLUDE_TAGS, MERGE_MAP


def clean_book_tags(book_tags: pd.DataFrame) -> pd.DataFrame:
    """Drop duplicate rows and invalid counts, then keep one count per (book, tag) pair."""
    df = book_tags.drop_duplicates()
    df = df[df["count"] > 0]
    return (
        df.groupby(["goodreads_book_id", "tag_id"], as_index=False)["count"]
        .max()
    )


def build_content(book_tags_clean: pd.DataFrame, tags: pd.DataFrame) -> pd.DataFrame:
    """Attach readable tag names, merge synonyms, drop excluded and placeholder tags."""
    tag_map = tags.copy()
    tag_map["tag_name"] = tag_map["tag_name"].replace(MERGE_MAP)
    tag_map = tag_map[~tag_map["tag_name"].isin(EXCLUDE_TAGS)]

    content = (
        book_tags_clean.merge(tag_map, on="tag_id", how="inner")
        .groupby(["goodreads_book_id", "tag_name"], as_index=False)["count"]
        .sum()
    )
    content = content[content["tag_name"].str.contains(r"[a-zA-Z]", regex=True)]
    assert (content["count"] > 0).all(), "Non-positive counts remain after cleaning"
    return content.reset_index(drop=True)
