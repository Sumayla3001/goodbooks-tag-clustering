"""Loads the three raw Goodbooks-10k CSV files."""
import pandas as pd

from .config import DATA_RAW


def load_raw():
    books = pd.read_csv(DATA_RAW / "books.csv")
    book_tags = pd.read_csv(DATA_RAW / "book_tags.csv")
    tags = pd.read_csv(DATA_RAW / "tags.csv")
    return books, book_tags, tags
