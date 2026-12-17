# 🌼 The Perfect Perfume

A small data-driven web app that analyzes how strongly two **perfume ingredients (notes)** are associated with each other, using the **lift** metric computed over more than 137,000 perfumes.

**Live demo:** https://the-perfect-perfume.streamlit.app

---

## Overview

Perfumers often combine certain notes again and again (for example *musk* and *amber*). This project measures that tendency from real data: pick two ingredients and the app tells you whether they appear together **more** or **less** often than you would expect by chance.

## How it works

### 1. Data
- Source: a perfumes dataset (Fragrantica-style) with **140,228 perfumes** and 59 columns.
- Each perfume has top, middle, base, and flat notes stored as text like `Orange:100|Bergamot:28|Basil:25`.

### 2. Cleaning and feature engineering
- Parsed the notes of every perfume into a clean list (lowercased and stripped).
- Merged top, middle, base, and flat notes into one set per perfume.
- Removed perfumes with no notes (2,560), leaving **137,668** perfumes.
- Encoded the notes with `MultiLabelBinarizer` into a binary perfume × ingredient matrix.

### 3. Lift
For two ingredients A and B:

```
Lift(A, B) = Support(A, B) / (Support(A) × Support(B))
```

- **Support(A)**: fraction of perfumes containing A.
- **Support(A, B)**: fraction of perfumes containing both A and B.

| Lift value | Meaning |
|---|---|
| > 1 | Appear together **more** than expected by chance (positive association) |
| < 1 | Appear together **less** than expected by chance (negative association) |
| = 1 | Independent |

Example from the data: `musk` and `amber` have a lift of about **1.29**.

The co-occurrence matrix is computed efficiently with a single matrix product (`Xᵀ · X`) instead of looping over pairs.

### 4. Filtering rare ingredients
The raw data has **2,590** unique ingredients, and many of them appear in only a handful of perfumes. That causes:
- A very large number of zero-lift pairs (never seen together).
- Unreliable, extremely large lift values for pairs seen only once or twice.

So only ingredients that appear in **at least 50 perfumes** are kept, leaving **794 ingredients**.

## Project structure

```
.
├── app.py                      # Streamlit app
├── lift_matrix.csv             # 794 × 794 lift matrix
├── cooccurrence_matrix.csv     # 794 × 794 co-occurrence counts
├── ingredient_support.csv      # Support of each ingredient
├── requirements.txt            # Python dependencies
└── the_perfect_perfume.ipynb   # Notebook: cleaning, lift computation, export
```

## Run locally

```bash
git clone https://github.com/mohraelmaher/The-Perfect-Prefume.git
cd The-Perfect-Prefume
pip install -r requirements.txt
streamlit run app.py
```

`requirements.txt`:

```
streamlit
pandas
```

## Using the app

1. Choose the first ingredient.
2. Choose the second ingredient.
3. Click **Analyze Ingredients** to see:
   - the **lift score**
   - the **co-occurrence count** (how many perfumes contain both)
   - whether the association is positive, negative, or that they never appear together

## Limitations

- Lift measures **statistical association in existing perfumes**, not whether two ingredients actually smell good together.
- Popular brands and trends can inflate the association between some notes.
- A lift of 0 means the pair never appeared together in the dataset, not that the combination is bad.

## Tech stack

Python · pandas · NumPy · scikit-learn · Streamlit

## Author

**Mohrael Maher Aiad**
[GitHub](https://github.com/mohraelmaher) · [LinkedIn](https://linkedin.com/in/mohrael-maher-6893a1347)
