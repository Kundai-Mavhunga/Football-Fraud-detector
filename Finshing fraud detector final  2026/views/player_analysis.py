import plotly.graph_objects as go
import streamlit as st

from src.data_loader import load_eligible
from src.model import run_model
from src.theme import GREEN, PURPLE, RED, hero, kpi, note, sign_class, style_fig

df, m = load_eligible(), run_model()
hero("Player Analysis", "Search a forward and see his 2025/26 numbers.")

f1, f2 = st.columns([1, 2])
clubs = ["All clubs"] + sorted(df["Club"].unique())
club = f1.selectbox("Filter by club", clubs)
pool = df if club == "All clubs" else df[df["Club"] == club]
name = f2.selectbox("Search / select a player (type to search)", sorted(pool["Player"]))
p = df[df["Player"] == name].iloc[0]

st.subheader(f"{p['Player']} · {p['Club']}")
a, b, c, d = st.columns(4)
with a: kpi("Goals", f"{int(p['G'])}", f"{p['G_per90']:.2f} per 90")
with b: kpi("xG", f"{p['xG']:.2f}", f"{p['xG/90']:.2f} per 90")
with c: kpi("G − xG", f"{p['G_minus_xG']:+.2f}", f"{p['G_minus_xG_per90']:+.3f} per 90", sign_class(p["G_minus_xG"]))
with d: kpi("Shots", f"{int(p['Shots'])}", f"{p['Shots_per90']:.2f} per 90")

st.write("")
left, right = st.columns([3, 2])
with left:
    fig = go.Figure(go.Bar(x=["Actual goals", "Expected goals (xG)"], y=[p["G"], p["xG"]],
                           marker_color=[GREEN if p["G_minus_xG"] >= 0 else RED, PURPLE],
                           text=[f"{p['G']:.0f}", f"{p['xG']:.2f}"], textposition="outside"))
    fig.update_layout(title="Goals vs xG")
    st.plotly_chart(style_fig(fig, 340), width="stretch")
with right:
    rank = int((df["G_minus_xG"] > p["G_minus_xG"]).sum()) + 1
    st.markdown("**All available statistics**")
    stats = {"Minutes": int(p["Min"]), "Shots": int(p["Shots"]), "xG": p["xG"], "npxG (no penalties)": p["npxG"],
             "xG per shot": p["xG/shot"], "xG per 90": p["xG/90"], "Goals": int(p["G"]),
             "Goals per 90": p["G_per90"], "Shots per 90": p["Shots_per90"],
             "G − xG": p["G_minus_xG"], "G − xG per 90": p["G_minus_xG_per90"],
             "G − xG rank": f"{rank} of {len(df)}"}
    st.dataframe({"Metric": list(stats), "Value": [str(v) for v in stats.values()]}, hide_index=True,
                 width="stretch", height=470)

diff = p["G_minus_xG"]
word = "more" if diff > 0 else "fewer" if diff < 0 else "exactly as many"
txt = (f"{p['Player']} scored <b>{int(p['G'])}</b> goals from <b>{p['xG']:.2f}</b> xG, "
       f"{'' if diff == 0 else f'{abs(diff):.2f} '}{word} than expected. ")
if p["Min"] < 1000:
    txt += f"He played only {int(p['Min'])} minutes, so this is a small sample and can change quickly."
note(txt)

st.markdown('#### <span class="tag actual">ACTUAL STATS ABOVE</span> vs <span class="tag">MODEL PREDICTION</span>', unsafe_allow_html=True)
t = m["test_results"]
row = t[t["Player"] == name]
if len(row):
    r = row.iloc[0]
    st.write(f"This player was in the model's test set: actual goals **{int(r['Actual_Goals'])}**, "
             f"model predicted **{r['Predicted_Goals']:.2f}**.")
else:
    st.caption("This player was in the model's training set, so no out-of-sample prediction is shown "
               "(predicting players the model learned from would be misleading).")
