#!/usr/bin/env python

'''
Purpose for the script:

3 tables
 - ST,CC and Lineage distribution
 only MLST results
 - ST by isolation source
metadata and MLST
 - Lineage by isolation source
metadata and MLST
give overview
 
'''

import pandas as pd
from pathlib import Path

# ------------------------------------
# Load metadata and results results
# ------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent


# metadata
METADATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "itol_metadata.tsv"
)

metadata = pd.read_csv(
    METADATA_FILE,
    sep="\t"
)

# MLST observed
MLST_FILE = (
    PROJECT_ROOT
    / "data"
    / "mlst_results.tsv"
)

mlst = pd.read_csv(
    MLST_FILE,
    sep="\t"
)

# -----------------------------------
# Merge results 
# -----------------------------------


summary = metadata.merge(
    mlst,
    left_on="ID",
    right_on="sample",
    suffixes=("_metadata", "_mlst"),
    how="inner"
)

# ------------------------------------
#  ST-CC-Lineage distribution table
# ------------------------------------
'''
Summarize MLST data

'''

# summarize data 
st_cc_lineage = (
    summary
    .groupby(
        ["ST_mlst", "CC_mlst", "Lineage_mlst"]
    )
    .size()
    .reset_index(name="N")
    .sort_values(
        "N",
        ascending=False
    )
)

# col names
st_cc_lineage.columns = [
    "ST",
    "CC",
    "Lineage",
    "N"
]

# percentages
st_cc_lineage["Percent"] = (
    st_cc_lineage["N"]
    / st_cc_lineage["N"].sum()
    * 100
).round(1)

# to tsv
ST_CC_FILE_TSV = (
    PROJECT_ROOT
    / "res"
    / "MLST_summary.tsv"
)

st_cc_lineage.to_csv(
    ST_CC_FILE_TSV,
    sep="\t",
    index=False
)

#To excel
ST_CC_FILE_EXCEL = (
    PROJECT_ROOT
    / "res"
    / "Table_MLST_summary.xlsx"
)

st_cc_lineage.to_excel(
    ST_CC_FILE_EXCEL,
    index=False
)

# ------------------------------------
#  ST by isolation source
# ------------------------------------
'''
Association of STs with by source
'''

# vs. 
st_source = pd.crosstab(
    summary["ST_mlst"],
    summary["Isolation_source"]
)

# total col
st_source["Total"] = st_source.sum(axis=1)

# sort by common ST
st_source = st_source.sort_values(
    "Total",
    ascending=False
)

# to tsv
ST_SOURCE_FILE_TSV = (
    PROJECT_ROOT
    / "res"
    / "ST_by_source.tsv"
)
st_source.to_csv(
    ST_SOURCE_FILE_TSV,
    sep="\t"
)

# to excel
ST_SOURCE_FILE_EXCEL = (
    PROJECT_ROOT
    / "res"
    / "Table_ST_by_source.xlsx"
)

st_source.to_excel(
    ST_SOURCE_FILE_EXCEL
)

# ------------------------------------
#  CC by isolation source
# ------------------------------------
'''
Association of CCs with by source
'''

# vs. 
cc_source = pd.crosstab(
    summary["CC_mlst"],
    summary["Isolation_source"]
)

# to tsv
CC_SOURCE_FILE = (
    PROJECT_ROOT
    / "res"
    / "CC_by_source.tsv"
)

cc_source.to_csv(
    CC_SOURCE_FILE,
    sep="\t"
)

# ------------------------------------
#  Lineage by isolation source
# ------------------------------------
'''
Association of Lineages with by source
'''

# vs. 
lineage_source = pd.crosstab(
    summary["Lineage_mlst"],
    summary["Isolation_source"]
)

# to tsv
LINEAGE_SOURCE_FILE = (
    PROJECT_ROOT
    / "res"
    / "Lineage_by_source.tsv"
)

lineage_source.to_csv(
    LINEAGE_SOURCE_FILE,
    sep="\t"
)

# ------------------------------------
#  ST by year
# ------------------------------------
'''
Which ST in which years
'''

# vs. 
st_year = pd.crosstab(
    summary["Isolation_year"],
    summary["ST_mlst"]
)

# to tsv
ST_YEAR_FILE = (
    PROJECT_ROOT
    / "res"
    / "ST_by_year.tsv"
)

st_year.to_csv(
    ST_YEAR_FILE,
    sep="\t"
)

# ------------------------------------
#  Isolate table
# ------------------------------------
'''
For details on Isolates. 
Useful as suppl. materiale.
'''

# summary data
detailed = summary[
    [
        "ID",
        "ST_mlst",
        "CC_mlst",
        "Lineage_mlst",
        "Isolation_source",
        "Isolation_year"
    ]
].copy()

# col name
detailed.columns = [
    "Isolate",
    "ST",
    "CC",
    "Lineage",
    "Source",
    "Year"
]

# to tsv
DETAIL_FILE_TSV = (
    PROJECT_ROOT
    / "res"
    / "MLST_detailed_table.tsv"
)

detailed.to_csv(
    DETAIL_FILE_TSV,
    sep="\t",
    index=False
)

# to excel 
DETAIL_FILE_EXCEL = (
    PROJECT_ROOT
    / "res"
    / "Table_MLST_detailed_table.xlsx"
)

detailed.to_excel(
    DETAIL_FILE_EXCEL,
    index=False
)

# ------ finish print statements -----------
print("Saved:")
print(ST_CC_FILE_TSV)
print(ST_SOURCE_FILE_TSV)
print(CC_SOURCE_FILE)
print(LINEAGE_SOURCE_FILE)
print(ST_YEAR_FILE)
print(DETAIL_FILE_TSV)