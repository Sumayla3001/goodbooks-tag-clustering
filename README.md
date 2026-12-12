# Goodbooks Tag Clustering

Unsupervised clustering of the 10,000 books in the [Goodbooks-10k](https://github.com/zygmuntz/goodbooks-10k) dataset, using the tags readers attach to each book. Books are grouped without predefined genre labels. Each resulting cluster is then named from its most common tags.

## Results

Final model: K-Means with k = 8, run on 50 SVD components of the log-scaled book × tag matrix.

| Metric | Value |
|---|---|
| Books | 10,000 |
| Tags kept (used by at least 100 books) | 1,085 |
| Variance kept by 50 SVD components | 0.649 |
| Silhouette score (sampled) | 0.189 |
| Davies–Bouldin index (lower is better) | 1.834 |

Silhouette scores around 0.2 are typical for tag data. The clusters are loose groupings, not sharply separated genres.

| ID | Name (manual label) | Books | Dominant tags |
|---|---|---|---|
| 0 | Graphic novels & manga | 383 | graphic-novels, comics, manga |
| 1 | Paranormal & urban fantasy | 1,344 | paranormal, urban-fantasy, supernatural |
| 2 | Biography & nonfiction | 1,573 | biography, history, memoir |
| 3 | Mystery & thriller | 1,418 | mystery, thriller, crime, suspense |
| 4 | Children's & middle-grade | 909 | children, childhood, juvenile |
| 5 | Contemporary romance | 1,241 | romance, contemporary, chick-lit |
| 6 | Literary & classic fiction | 2,063 | historical-fiction, classics, literary-fiction |
| 7 | Science fiction & fantasy | 1,069 | science-fiction, sci-fi-fantasy, speculative-fiction |

Cluster 6 is the weakest. Its tags are mostly generic (`fiction`, `novels`). Cluster names are assigned by hand, and cluster IDs depend on the random seed (42).

## Pipeline

1. **Cleaning** (`src/preprocess.py`): remove duplicate rows and invalid counts (zero or negative), merge duplicate (book, tag) pairs, merge synonyms, drop reading-status and format tags, and drop placeholder tags with no letters.
2. **Feature matrix** (`src/features.py`): keep tags used by at least 100 books, build a book × tag count matrix, and apply `log1p`.
3. **Dimensionality reduction** (`src/clustering.py`): row-normalize the matrix and reduce it to 50 components with truncated SVD.
4. **Clustering**: K-Means (k = 8) on all books, plus Ward hierarchical clustering on a 2,000-book sample and DBSCAN for comparison.
5. **Evaluation and profiling** (`src/evaluation.py`): silhouette and Davies–Bouldin scores, plus top tags and example titles per cluster.

## Setup

Requires Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Data

The dataset is not included in this repository. Download the three CSV files from the [goodbooks-10k repository](https://github.com/zygmuntz/goodbooks-10k) and place them in `data/raw/`:

- `books.csv`
- `book_tags.csv`
- `tags.csv`

Check the source repository for the dataset's license before redistributing it.

## Running

Run the full pipeline from the command line:

```bash
python run_pipeline.py
```

This writes intermediate files to `data/processed/`, the K-Means labels to `models/`, and `cluster_summary.csv` and `metrics.json` to `reports/`.

Or run the notebooks in order, from `01` to `07`. Each notebook imports its logic from `src/`, so the notebooks and the script produce the same results.

## Project structure

```
goodbooks-tag-clustering/
├── data/
│   ├── raw/                  # place books.csv, book_tags.csv, tags.csv here
│   └── processed/            # generated intermediate files
├── models/                   # generated cluster labels
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_preprocessing.ipynb
│   ├── 03_feature_engineering.ipynb
│   ├── 04_kmeans_clustering.ipynb
│   ├── 05_hierarchical_clustering.ipynb
│   ├── 06_dbscan_clustering.ipynb
│   └── 07_model_evaluation.ipynb
├── reports/                  # generated summaries and metrics
├── src/
│   ├── __init__.py
│   ├── config.py             # paths, parameters, tag rules
│   ├── data.py               # loads the raw CSVs
│   ├── preprocess.py         # cleaning and tag merging
│   ├── features.py           # book × tag matrix
│   ├── clustering.py         # SVD and K-Means sweep
│   └── evaluation.py         # cluster profiles
├── run_pipeline.py
├── requirements.txt
└── README.md
```

## Limitations

- Tags are user-generated and inconsistent. Synonym merging and the exclusion list are manual, so some noise remains.
- The clusters overlap. Silhouette scores are low, so treat the groups as useful themes rather than exact genres.
- Ward hierarchical clustering and DBSCAN run on samples or on the reduced matrix, because pairwise computations are expensive on all 10,000 books.

## License

MIT. See `LICENSE`.

## Publishing to GitHub

```bash
git init
git add .
git commit -m "Initial commit: tag-based book clustering"
git branch -M main
git remote add origin https://github.com/<your-username>/goodbooks-tag-clustering.git
git push -u origin main
```
