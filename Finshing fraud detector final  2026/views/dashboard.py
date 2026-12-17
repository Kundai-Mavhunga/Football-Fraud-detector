import plotly.express as px
import streamlit as st

from src.data_loader import load_eligible
from src.model import run_model
from src.theme import GREEN, PURPLE, RED, hero, kpi, note, sign_class, style_fig

df, m = load_eligible(), run_model()
avg = df["G_minus_xG"].mean()

hero("Premier League Forward Fraud Detector",
     "Which forwards scored more, or fewer, goals than their expected goals (xG) suggested in 2025/26?")

c1, c2, c3, c4 = st.columns(4)
with c1: kpi("Players analysed", f"{len(df)}", "forwards with 450+ minutes")
with c2: kpi("Model R²", f"{m['r2']:.4f}", f"on {m['n_test']} test players")
with c3: kpi("Model MAE", f"{m['mae']:.3f}", "goals, average error")
with c4: kpi("Average G − xG", f"{avg:+.2f}", "goals per player", sign_class(avg))

st.write("")
note("<b>What the model does:</b> a Linear Regression uses a player's minutes, shots and xG to estimate his "
     "season goals. It was trained on 73 players and tested on 19 it had not seen. "
     "<b>G − xG</b> (actual goals minus expected goals) is the finishing measure; it comes straight from the data, "
     "not from the model.")

left, right = st.columns(2)
cols = ["Player", "Club", "Min", "G", "xG", "G_minus_xG"]
with left:
    st.subheader("Top finishing overperformers")
    top = df.nlargest(10, "G_minus_xG")
    fig = px.bar(top, x="G_minus_xG", y="Player", orientation="h", text="G_minus_xG",
                 color_discrete_sequence=[GREEN], hover_data=["Club", "G", "xG"])
    fig.update_yaxes(autorange="reversed", title=None); fig.update_xaxes(title="Goals − xG", range=[0, top['G_minus_xG'].max()*1.2])
    fig.update_traces(texttemplate="%{text:+.2f}", textposition="outside", cliponaxis=False)
    st.plotly_chart(style_fig(fig, 380), width="stretch")
with right:
    st.subheader("Top finishing underperformers")
    bot = df.nsmallest(10, "G_minus_xG")
    fig = px.bar(bot, x="G_minus_xG", y="Player", orientation="h", text="G_minus_xG",
                 color_discrete_sequence=[RED], hover_data=["Club", "G", "xG"])
    fig.update_yaxes(autorange="reversed", title=None); fig.update_xaxes(title="Goals − xG", range=[bot['G_minus_xG'].min()*1.2, 0])
    fig.update_traces(texttemplate="%{text:+.2f}", textposition="outside", cliponaxis=False)
    st.plotly_chart(style_fig(fig, 380), width="stretch")

st.subheader("Actual vs predicted goals (test set)")
t = m["test_results"]
fig = px.scatter(t, x="Actual_Goals", y="Predicted_Goals", hover_name="Player",
                 hover_data=["Club", "xG"], color_discrete_sequence=[PURPLE])
mx = max(t["Actual_Goals"].max(), t["Predicted_Goals"].max()) + 1
fig.add_shape(type="line", x0=0, y0=0, x1=mx, y1=mx, line=dict(color="#9AA3C7", dash="dash"))
fig.update_traces(marker=dict(size=11, line=dict(width=1, color="white")))
fig.update_xaxes(title="Actual goals"); fig.update_yaxes(title="Predicted goals (model)")
st.plotly_chart(style_fig(fig, 430), width="stretch")
st.caption("Dashed line = perfect prediction. Only the 19 test players are shown; the model never saw them in training.")

st.subheader("Dataset preview")
q = st.text_input("Search player or club", placeholder="e.g. Haaland, Arsenal")
view = df[["Player", "Club", "Min", "Shots", "xG", "G", "G_minus_xG", "Shots_per90", "G_minus_xG_per90"]]
if q:
    mask = view["Player"].str.contains(q, case=False) | view["Club"].str.contains(q, case=False)
    view = view[mask]
st.dataframe(view.rename(columns={"G_minus_xG": "G − xG", "Shots_per90": "Shots/90", "G_minus_xG_per90": "G − xG /90"}),
             hide_index=True, width="stretch", height=300)
