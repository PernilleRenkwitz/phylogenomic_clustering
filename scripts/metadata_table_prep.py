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

