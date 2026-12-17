"""The notebook's Linear Regression model, unchanged (same features, split and seed)."""
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

from src.data_loader import load_eligible

FEATURES = ["Min", "Shots", "xG"]
TARGET = "G"


@st.cache_data
def run_model() -> dict:
    df = load_eligible()
    x, y = df[FEATURES], df[TARGET]
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

    model = LinearRegression().fit(x_train, y_train)
    y_pred = model.predict(x_test)

    results = df.loc[y_test.index, ["Player", "Club", "Min", "Shots", "xG"]].copy()
    results["Actual_Goals"] = y_test
    results["Predicted_Goals"] = y_pred.round(2)
    results["Error"] = (results["Predicted_Goals"] - results["Actual_Goals"]).round(2)

    return {
        "n_train": len(x_train), "n_test": len(x_test),
        "mae": mean_absolute_error(y_test, y_pred),
        "rmse": float(np.sqrt(mean_squared_error(y_test, y_pred))),
        "r2": r2_score(y_test, y_pred),
        "coefs": pd.DataFrame({"Feature": FEATURES, "Coefficient": model.coef_}),
        "intercept": float(model.intercept_),
        "test_results": results.sort_values("Actual_Goals", ascending=False),
    }
