#!/usr/bin/env python

'''
Script for comparing the results 
from the metadata and the MLST analysis

'''

import pandas as pd
from pathlib import Path

# -----------------------------------
#          Load metadata data 
# ----------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# metadata
PREDICT_FILE = (
    PROJECT_ROOT
    / "data"
    / "Lm_disinfectant_tolerance_Supplementary_material_11052024.xlsx"
)

raw = pd.read_excel(
    PREDICT_FILE,
    sheet_name="Table S1"
)

raw.columns = raw.iloc[0]
df = raw.iloc[1:].copy()

metadata = df[
    [
        "Accession_number",
        "Country_of_collection",
        "phylogenetic_lineage",
        "clonal_complex",
        "sequence_type"
    ]
].copy()

# -----------------------------------------------
#    load MLST RESULTS
# ----------------------------------------------


OBSERVED_FILE = (
    PROJECT_ROOT
    / "data"
    / "mlst_results.tsv"
)

mlst = pd.read_csv(
    OBSERVED_FILE,
    sep="\t"
)

# -----------------------------------
#        Clean metadata
# -----------------------------------

metadata["Accession_number"] = (
    metadata["Accession_number"]
    .astype(str)
    .str.strip()
    .str.split()
    .str[0]
)

metadata["Country_of_collection"] = (
    metadata["Country_of_collection"]
    .astype(str)
    .str.strip()
)

metadata["phylogenetic_lineage"] = (
    metadata["phylogenetic_lineage"]
    .astype(str)
    .str.strip()
    .str.upper()
    .str.replace("1", "I", regex=False)
    .str.replace("L", "I", regex=False)
)

# ------------------------------------------
#       filter for danish isolates 
# ------------------------------------------

metadata = metadata[
    metadata["Country_of_collection"] == "Denmark"
].copy()

# ----------- check -----------------
print(
    f"Danish isolates found: {len(metadata)}"
)


# ----------------------------------------
#   Rename col 
# ----------------------------------------
metadata = metadata.rename(
    columns={
        "sequence_type": "ST_metadata",
        "clonal_complex": "CC_metadata",
        "phylogenetic_lineage": "Lineage_metadata"
    }
)

# ----------------------------------------
#   Create mapping to run_accession 
# ----------------------------------------
'''
This is done, since the names of the isolates
have been changed from their "Accession number" 
to their "run_accession" in the tree. 
'''

mapping = []

#gets run_accession from ENA
for acc in metadata["Accession_number"]:

    print(f"Processing {acc}")

    url = (
        "https://www.ebi.ac.uk/ena/portal/api/filereport"
        f"?accession={acc}"
        "&result=read_run"
        "&fields=run_accession"
        "&format=tsv"
    )

    try:

        ena = pd.read_csv(
            url,
            sep="\t"
        )

        if len(ena):

            mapping.append({
                "Accession_number": acc,
                "run_accession":
                    ena.loc[0, "run_accession"]
            })

        else:

            print(
                f"No run accession for {acc}"
            )

    except Exception as e:

        print(
            f"Failed {acc}: {e}"
        )

mapping_df = pd.DataFrame(mapping)

# -------- check -------------
print(f"Metadata rows: {len(metadata)}")
print(f"Mapped rows:   {len(mapping_df)}")

# ----------------------------------------------
#   add run_accession back to metadata  
# ----------------------------------------------

# merge acc with run_acc
metacompare_df = metadata.merge(
    mapping_df,
    on="Accession_number",
    how="left"
)

# -----------------------------------
# Merge metadata and MLST results
# -----------------------------------

comparison = metacompare_df.merge(
    mlst,
    left_on="run_accession",
    right_on="sample",
    how="inner"
)

# -------------- Sanity check ----------------
print(comparison.columns.tolist())

# -------------------------------------------------
#  Does all isolates exist in both files? 
# -------------------------------------------------
print(
    f"Metadata isolates: {metacompare_df['run_accession'].nunique()}"
)

print(
    f"MLST isolates: {mlst['sample'].nunique()}"
)

print(
    f"Shared isolates: {comparison['run_accession'].nunique()}"
)

# ----------- Are any isolates missing? --------
missing_from_mlst = (
    set(metacompare_df["run_accession"])
    - set(mlst["sample"])
)

print(
    f"Missing from MLST: {len(missing_from_mlst)}"
)

# show missing
missing_rows = metacompare_df[
    metacompare_df["run_accession"].isin(
        missing_from_mlst
    )
]

print("\nMetadata for missing isolates:")
print(missing_rows)

# --------------------------------------
#        Compare
# --------------------------------------

# ST (Sequence Type)
comparison["ST_match"] = (
    comparison["ST_metadata"].astype(str)
    == comparison["ST"].astype(str)
)

# Clonal Complex
comparison["CC_match"] = (
    comparison["CC_metadata"].astype(str)
    == comparison["CC"].astype(str)
)

# Lineage
comparison["Lineage_match"] = (
    comparison["Lineage_metadata"].astype(str)
    == comparison["Lineage"].astype(str)
)

# ---------- Print same ----------------

# ST
print(
    f"ST agreement: "
    f"{comparison['ST_match'].sum()}/"
    f"{len(comparison)}"
)

# CC
print(
    f"CC agreement: "
    f"{comparison['CC_match'].sum()}/"
    f"{len(comparison)}"
)

# Lineage
print(
    f"Lineage agreement: "
    f"{comparison['Lineage_match'].sum()}/"
    f"{len(comparison)}"
)

# ---------- Print differences ----------------

# ST
st_disagree = comparison[
    ~comparison["ST_match"]
]
print("ST Disagree on:")
print(
    st_disagree[
        [
            "run_accession",
            "ST_metadata",
            "ST"
        ]
    ]
)

# CC
cc_disagree = comparison[
    ~comparison["CC_match"]
]
print("CC Disagree on:")
print(
    cc_disagree[
        [
            "run_accession",
            "CC_metadata",
            "CC"
        ]
    ]
)

# Lineage
lineage_disagree = comparison[
    ~comparison["Lineage_match"]
]
print("Lineage Disagree on:")
print(
    lineage_disagree[
        [
            "run_accession",
            "Lineage_metadata",
            "Lineage"
        ]
    ]
)

