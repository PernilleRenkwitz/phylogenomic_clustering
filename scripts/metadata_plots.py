#!/usr/bin/env python


# libraries
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

# ---------- Load data ------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent

FILE = (
    PROJECT_ROOT
    / "data"
    / "Lm_disinfectant_tolerance_Supplementary_material_11052024.xlsx"
)

raw = pd.read_excel(
    FILE,
    sheet_name="Table S1"
)


# First row contains true headers
raw.columns = raw.iloc[0]
df = raw.iloc[1:].copy()

# ---------- Select metadata -----------

metadata = df[
    [
        "Accession_number",
        "Isolation_year",
        "Country_of_collection",
        "Isolation_source"
    ]
].copy()


# -------- Clean data -------------

#danish isolates
metadata = metadata[
    metadata["Country_of_collection"] == "Denmark"
].copy()

#year groups
metadata["Isolation_year"] = pd.to_numeric(
    metadata["Isolation_year"],
    errors="coerce")

#handle NaNs/ unknowns
metadata["Isolation_year"] = (
    metadata["Isolation_year"]
    .fillna(0)
)

#isolation source fixes leading spaces
metadata["Isolation_source"] = (
    metadata["Isolation_source"]
    .astype(str)
    .str.strip()
)

# remove?
metadata["Year_group"] = pd.cut(
    metadata["Isolation_year"],
    bins=[1980, 1990, 2000, 2010, 2020],
    labels=[
        "1980-1989",
        "1990-1999",
        "2000-2009",
        "2010-2019"
    ]
)

# --------- Color palette ----------

palette = {
    "Human": "#1f77b4",
    "Food": "#ff7f0e",
    "Production environment": "#2ca02c",
    "Unknown": "#d62728"
}


# ---------- Create figure bases -------

fig, axes = plt.subplots(
    1,
    2,
    figsize=(14, 8)
)

# ---------- stasistics part for now -------------
# Count isolates in each source category
source_counts = metadata["Isolation_source"].value_counts()

print(source_counts)


# ------------ A. Isolation year dist ----------

# Exclude Unknown only for the timeline plot
timeline_data = metadata[
    metadata["Isolation_source"] != "Unknown"
].copy()

sns.histplot(
    data=timeline_data,
    x="Isolation_year",
    hue="Isolation_source",
    multiple="stack",
    bins=20,
    palette=palette,
    ax=axes[0]
)

axes[0].set_title("A. Isolates by year")
axes[0].set_xlabel("Isolation year")

# ---------- B. Isolate source dist ----------

source_counts = (
    metadata["Isolation_source"]
    .value_counts()
)

sns.barplot(
    x=source_counts.values,
    y=source_counts.index,
    hue=source_counts.index,
    palette=palette,
    legend=False,
    ax=axes[1]
)

axes[1].set_title("C. Isolation source")
axes[1].set_xlabel("Number of isolates")
axes[1].set_ylabel("")


# ----------- final formatting -----------------

OUT_DIR = Path("figures")
OUT_DIR.mkdir(exist_ok=True)

plt.tight_layout()

plt.savefig(
    OUT_DIR / "metadata_overview.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print(metadata["Isolation_source"].unique())