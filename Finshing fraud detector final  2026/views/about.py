import streamlit as st

from src.data_loader import load_eligible, load_raw
from src.model import run_model
from src.theme import hero

raw, df, m = load_raw(), load_eligible(), run_model()
hero("About the Project", "A beginner data analytics and machine learning project in Python.")

st.subheader("Purpose")
st.write("Find which Premier League forwards scored more or fewer goals than their expected goals (xG) suggested "
         "in 2025/26, and test whether a simple model can estimate goals from minutes, shots and xG.")

st.subheader("The dataset")
st.write(f"Forwards tables collected from **xg-edge.com** (3 pages, {len(raw)} players). Columns: Player, Club, Min, Shots, "
         f"xG, npxG, xG/shot, xG/90, G. Players were kept if they had **450+ minutes** and did not play for the relegated clubs "
         f"(Burnley, West Ham United, Wolverhampton), leaving **{len(df)}** players. "
         "The data is a saved snapshot: this website is **not** connected to any live football source. "
         "The dataset has no assists column, so assists are not analysed.")

st.subheader("Tools and technologies")
st.write("Python · pandas · NumPy · Matplotlib · scikit-learn · Jupyter Notebook · Streamlit · Plotly")

st.subheader("Machine learning approach")
st.write(f"Linear Regression (Min, Shots, xG → G) with an 80/20 train/test split. "
         f"Test results: R² {m['r2']:.4f}, MAE {m['mae']:.3f}, RMSE {m['rmse']:.3f}.")

st.subheader("Main findings")
top, bot = df.nlargest(1, "G_minus_xG").iloc[0], df.nsmallest(1, "G_minus_xG").iloc[0]
st.markdown(f"- Biggest overperformer by total G − xG: **{top['Player']}** ({top['G_minus_xG']:+.2f}).\n"
            f"- Biggest underperformer: **{bot['Player']}** ({bot['G_minus_xG']:+.2f}).\n"
            f"- Across all {len(df)} players, average G − xG is {df['G_minus_xG'].mean():+.2f}.\n"
            "- xG was the strongest predictor of goals in the model; shots added little and minutes almost nothing.")

st.subheader("Current limitations")
st.markdown("- One season only; finishing is noisy and luck plays a big part.\n"
            "- Small test set (19 players).\n"
            "- xG includes penalties and goals include penalty goals.\n"
            "- Per-90 values swing a lot for players with few minutes.")

st.subheader("Future improvements (not built yet)")
st.markdown("- Compare goals minus penalties with npxG.\n- Add the 2026/27 season as a dated, incomplete comparison.\n"
            "- Try cross-validation and other models.")
