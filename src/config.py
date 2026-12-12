"""Paths, parameters, and tag-cleaning rules shared by the pipeline and notebooks."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
MODELS_DIR = ROOT / "models"
REPORTS_DIR = ROOT / "reports"

RANDOM_STATE = 42
MIN_BOOKS_PER_TAG = 100   # keep only tags used by at least this many books
SVD_COMPONENTS = 50
K_FINAL = 8

# Tags that describe a reader's shelf, status, format, or year rather than a book's content
EXCLUDE_TAGS = {
    "to-read", "currently-reading", "favorites", "favourites",
    "books-i-own", "owned", "owned-books", "to-buy", "library",
    "kindle", "audiobook", "audiobooks", "audio", "ebook", "ebooks", "e-book",
    "default", "series", "adult", "my-library", "wish-list", "book-club",
    "i-own", "my-books", "abandoned", "to-read-non-fiction",
    "read-in-2013", "read-in-2014", "read-in-2015", "read-in-2016",
    "read-in-2017", "read-in-2018", "read-in-2019", "read-in-2020",
}

# Synonyms merged into one canonical tag name
MERGE_MAP = {
    "sci-fi": "science-fiction",
    "nonfiction": "non-fiction",
    "ya": "young-adult",
    "ebooks": "ebook",
    "e-book": "ebook",
    "childrens": "children",
    "children-s": "children",
    "children-s-books": "children",
    "children-s-literature": "children",
    "children-s-lit": "children",
    "childrens-books": "children",
    "kids-books": "children",
    "kids": "children",
    "juvenile": "children",
    "middle-grade": "children",
    "graphic-novel": "graphic-novels",
    "graphic": "graphic-novels",
    "comic": "comics",
    "comic-books": "comics",
    "comics-graphic-novels": "graphic-novels",
    "graphic-novels-comics": "graphic-novels",
    "comics-and-graphic-novels": "graphic-novels",
    "graphic-novels-and-comics": "graphic-novels",
    "mysteries": "mystery",
    "novel": "novels",
    "scifi-fantasy": "sci-fi-fantasy",
    "fantasy-sci-fi": "sci-fi-fantasy",
    "science-fiction-fantasy": "sci-fi-fantasy",
    "scifi": "science-fiction",
}
