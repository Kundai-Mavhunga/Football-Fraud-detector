"""Loads the saved dataset and applies the SAME filtering/calculations as the notebook."""
from pathlib import Path

import pandas as pd
import streamlit as st

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "forwards_2025_26.csv"

# Same rules as the notebook: at least 450 minutes, drop relegated clubs.
MIN_MINUTES = 450
EXCLUDED_CLUBS = ["Wolverhampton Wanderers", "Wolverhampton", "Burnley", "West Ham United"]


@st.cache_data
def load_raw() -> pd.DataFrame:
    return pd.read_csv(DATA_FILE)


@st.cache_data
def load_eligible() -> pd.DataFrame:
    """The 92 eligible players, with the notebook's calculated columns.

    The original row index is kept on purpose: the notebook's train/test split
    depends on the row order, so keeping it lets us reproduce its results exactly.
    """
    df = load_raw()
    out = df[(df["Min"] >= MIN_MINUTES) & (~df["Club"].isin(EXCLUDED_CLUBS))].copy()
    out["G_minus_xG"] = (out["G"] - out["xG"]).round(2)
    out["G_minus_xG_per90"] = (out["G_minus_xG"] / out["Min"] * 90).round(3)
    out["Shots_per90"] = (out["Shots"] / out["Min"] * 90).round(2)
    # Derived from existing columns (not in the notebook, but simple maths on it)
    out["G_per90"] = (out["G"] / out["Min"] * 90).round(2)
    return out


@st.cache_data
def club_summary() -> pd.DataFrame:
    """Same as the notebook's club_finishing_summary."""
    df = load_eligible()
    c = df.groupby("Club", as_index=False).agg(
        Players=("Player", "count"), Total_Minutes=("Min", "sum"),
        Goals=("G", "sum"), xG=("xG", "sum"), Shots=("Shots", "sum"))
    c["xG"] = c["xG"].round(2)
    c["G_minus_xG"] = (c["Goals"] - c["xG"]).round(2)
    c["G_minus_xG_per90"] = (c["G_minus_xG"] / c["Total_Minutes"] * 90).round(3)
    return c.sort_values("G_minus_xG_per90", ascending=False)
