import plotly.express as px
import streamlit as st

from src.model import run_model
from src.theme import GREEN, PURPLE, hero, kpi, note, style_fig

m = run_model()
hero("Model Insights", "A basic Linear Regression that estimates season goals from minutes, shots and xG.")

a, b, c, d = st.columns(4)
with a: kpi("R²", f"{m['r2']:.4f}", "test set")
with b: kpi("MAE", f"{m['mae']:.3f}", "goals")
with c: kpi("RMSE", f"{m['rmse']:.3f}", "goals")
with d: kpi("Train / Test", f"{m['n_train']} / {m['n_test']}", "players (80/20 split)")

st.write("")
note("<b>Important:</b> <i>predicted</i> goals come from the model; <i>actual</i> goals and G − xG come from the "
     "dataset. The model is a learning exercise, not a verdict on any player. R² of 0.87 means it explained about "
     "87% of the variation in goals <b>in this small test set</b>. It does <b>not</b> mean the model is 87% accurate.")

st.subheader("Actual vs predicted goals")
t = m["test_results"]
fig = px.scatter(t, x="Actual_Goals", y="Predicted_Goals", hover_name="Player", hover_data=["Club", "Min", "Shots", "xG"],
                 color_discrete_sequence=[PURPLE])
mx = max(t["Actual_Goals"].max(), t["Predicted_Goals"].max()) + 1
fig.add_shape(type="line", x0=0, y0=0, x1=mx, y1=mx, line=dict(color="#9AA3C7", dash="dash"))
fig.update_traces(marker=dict(size=11, line=dict(width=1, color="white")))
fig.update_xaxes(title="Actual goals"); fig.update_yaxes(title="Predicted goals")
st.plotly_chart(style_fig(fig, 440), width="stretch")

st.subheader("Test-set predictions")
st.dataframe(t.rename(columns={"Actual_Goals": "Actual goals", "Predicted_Goals": "Predicted goals",
                               "Error": "Predicted − actual"}), hide_index=True, width="stretch")

l, r = st.columns(2)
with l:
    st.subheader("Model coefficients")
    cf = m["coefs"].copy()
    cf["Coefficient"] = cf["Coefficient"].round(5)
    st.dataframe(cf, hide_index=True, width="stretch")
    st.caption(f"Intercept: {m['intercept']:.4f}")
    st.markdown("- **xG (0.856):** strongest effect; each extra 1.0 xG adds about 0.86 predicted goals.\n"
                "- **Shots (0.036):** small positive effect once xG is known.\n"
                "- **Minutes (−0.0002):** almost zero; the negative sign is not a real “more minutes, fewer goals” effect.")
with r:
    st.subheader("How it works here")
    st.markdown("""
1. Take the 92 eligible forwards (450+ minutes, relegated clubs removed).
2. Features: **Min, Shots, xG**. Target: **G** (actual goals).
3. Split randomly: 73 players to train, 19 to test (`random_state=42`).
4. Linear Regression finds a weight for each feature so the weighted sum best matches goals in the training set.
5. Predict the 19 unseen players and compare with their actual goals using MAE, RMSE and R².
""")

st.subheader("Limitations")
st.markdown("""
- Only **19 test players**, so the scores could change a lot with a different split.
- It predicts **season totals from season totals**, not future matches.
- xG is already a strong goal estimate, so a high R² is partly expected.
- No cross-validation or other models were compared.
- Players' goals include penalties, and the dataset has one season only.
""")
