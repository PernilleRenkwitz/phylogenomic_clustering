#!/usr/bin/env python

import pandas as pd
from pathlib import Path

# -----------------------------
#       Workflow 
# -----------------------------

'''
The overall work process is: 

mlst results
    ↓
filter Country_of_collection to Denmark
    ↓
Clean accession numbers
    ↓
ENA lookup
    ↓
Merge run_accession to metadata
    ↓
iTOL table ready file

The project structure is: 
INSERT HERE LATER!

'''

# -----------------------------
#    load metadata
# -----------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

META_FILE = (
    PROJECT_ROOT
    / "data"
    / "Lm_disinfectant_tolerance_Supplementary_material_11052024.xlsx"
)

raw = pd.read_excel(
    META_FILE,
    sheet_name="Table S1"
)

# real headers are in first row
raw.columns = raw.iloc[0]
df = raw.iloc[1:].copy()

# -----------------------------
#    load metadata
# -----------------------------

MLST_FILE = (
    PROJECT_ROOT
    / "data"
    / "mlst_results.tsv"
)

mlst = pd.read_csv(
    MLST_FILE,
    sep="\t"
)

# -----------------------------
#      Select columns 
# -----------------------------

metadata = df[
    [
        "Accession_number",
        "Isolation_year",
        "Country_of_collection",
        "Isolation_source"
    ]
].copy()

# -----------------------------
#      clean columns 
# -----------------------------

'''
Cleans columns of any weird spacing
'''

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

metadata["Isolation_source"] = (
    metadata["Isolation_source"]
    .astype(str)
    .str.strip()
)

metadata["Isolation_year"] = pd.to_numeric(
    metadata["Isolation_year"],
    errors="coerce"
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
#   Merge run_accession back to metadata as ID 
#   and merge MLST results ST, CC, lineage 
# ----------------------------------------------

# merge acc with run_acc
itol_df = metadata.merge(
    mapping_df,
    on="Accession_number",
    how="left"
)

# merge mlst results ST, CC, Lineage
itol_df = itol_df.merge(
    mlst[
        [
            "sample",
            "ST",
            "CC",
            "Lineage"
        ]
    ],
    left_on="run_accession",
    right_on="sample",
    how="left"
)

# Make ST categorical for iTOL
itol_df["ST"] = (
    "ST" + itol_df["ST"].astype(str)
)

# ----------------------------------------------
#           prep iTOL table file and another
#              Then save
# ----------------------------------------------

# ----- Tree ends and iTOL prep --------
itol_df["ID"] = itol_df["run_accession"]
itol_df["Label"] = itol_df["run_accession"]

# compare names file
name_df = itol_df[
    ["ID",
    "Accession_number",
    "Isolation_year",
    "Isolation_source",
    "Lineage",
    "CC",
    "ST"
    ]
]


# itol file
itol_df = itol_df[
    [
        "ID",
        "Label",
        "Isolation_year",
        "Country_of_collection",
        "Isolation_source",
        "Lineage",
        "CC",
        "ST"
    ]
]

# ------- extra check of missing accessions -----------

missing_mlst = itol_df[
    ["ST", "CC", "Lineage"]
].isna().any(axis=1)

print(
    f"Isolates missing MLST assignment: "
    f"{missing_mlst.sum()}"
)

# -------- Save to file ----------

OUTFILE = (
    PROJECT_ROOT
    / "data"
    / "itol_metadata.tsv"
)

itol_df.to_csv(
    OUTFILE,
    sep="\t",
    index=False
)

print(
    f"Saved {len(itol_df)} isolates"
)

# -------------------------------------------------------- 
#  save accession numbers side by run accession numbers
# --------------------------------------------------------
'''
file with both to compare save
'''

NAME_OUTFILE = (
    PROJECT_ROOT
    / "data"
    / "mlst_with_acc.tsv"
)

name_df.to_csv(
    NAME_OUTFILE,
    sep="\t",
    index=False
)