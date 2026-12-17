import plotly.express as px
import streamlit as st

from src.data_loader import club_summary, load_eligible
from src.theme import GREEN, PURPLE, RED, hero, note, style_fig

df = load_eligible()
hero("Finishing Analysis", "Who scored above or below their xG, and by how much?")

note("<b>G − xG = actual goals − expected goals.</b> Positive (green) means a player scored more than the chances "
     "he had would typically produce; negative (red) means fewer. <b>This does not prove a player is a "
     "“fraud” or an elite finisher.</b> One season is a small sample, and results are also affected by luck, "
     "chance quality, penalties (xG includes them) and minutes played. “Fraud” is only the project's fun name.")

with st.sidebar:
    st.markdown("### Finishing filters")
    clubs = st.multiselect("Clubs", sorted(df["Club"].unique()))
    min_min = st.slider("Minimum minutes", 450, int(df["Min"].max()), 450, step=50)
    metric_label = st.radio("Rank by", ["Total G − xG", "G − xG per 90"])
    n = st.slider("Players per chart", 5, 20, 10)

metric = "G_minus_xG" if metric_label == "Total G − xG" else "G_minus_xG_per90"
f = df[df["Min"] >= min_min]
if clubs:
    f = f[f["Club"].isin(clubs)]

if f.empty:
    st.warning("No players match these filters.")
    st.stop()

pos, neg = f[f["G_minus_xG"] > 0], f[f["G_minus_xG"] < 0]
st.caption(f"{len(f)} players shown · {len(pos)} positive · {len(neg)} negative")

l, r = st.columns(2)
for col, data, title, colour, asc in [(l, pos, "Overperformers (positive)", GREEN, False),
                                      (r, neg, "Underperformers (negative)", RED, True)]:
    with col:
        st.subheader(title)
        top = data.sort_values(metric, ascending=asc).head(n)
        if top.empty:
            st.info("None with these filters."); continue
        fig = px.bar(top, x=metric, y="Player", orientation="h", text=metric,
                     color_discrete_sequence=[colour], hover_data=["Club", "Min", "G", "xG"])
        fig.update_yaxes(autorange="reversed", title=None)
        fig.update_xaxes(title=metric_label, range=([0, top[metric].max()*1.2] if not asc else [top[metric].min()*1.2, 0]))
        fig.update_traces(texttemplate="%{text:+.2f}", textposition="outside", cliponaxis=False)
        st.plotly_chart(style_fig(fig, 60 + 34 * len(top)), width="stretch")

st.subheader("Goals vs xG for every player")
fp = f.assign(Finishing=f["G_minus_xG"].apply(lambda v: "Above xG" if v > 0 else "Below xG" if v < 0 else "Level"))
fig = px.scatter(fp, x="xG", y="G", color="Finishing", hover_name="Player",
                 hover_data=["Club", "Min", "G_minus_xG"],
                 color_discrete_map={"Above xG": GREEN, "Below xG": RED, "Level": PURPLE})
mx = max(fp["xG"].max(), fp["G"].max()) + 1
fig.add_shape(type="line", x0=0, y0=0, x1=mx, y1=mx, line=dict(color="#9AA3C7", dash="dash"))
fig.update_traces(marker=dict(size=10, line=dict(width=1, color="white")))
fig.update_xaxes(title="Expected goals (xG)"); fig.update_yaxes(title="Actual goals")
st.plotly_chart(style_fig(fig, 450), width="stretch")
st.caption("Above the dashed line = scored more than xG. Below = scored fewer.")

st.subheader("Full ranking")
rk = f.sort_values(metric, ascending=False)[["Player", "Club", "Min", "G", "xG", "G_minus_xG", "G_minus_xG_per90"]].reset_index(drop=True)
rk.insert(0, "Rank", rk.index + 1)
st.dataframe(rk.rename(columns={"G_minus_xG": "G − xG", "G_minus_xG_per90": "G − xG /90"}),
             hide_index=True, width="stretch", height=380)

st.subheader("Club comparison")
st.caption("Totals for the eligible forwards only, not whole teams.")
cs = club_summary()
fig = px.bar(cs.sort_values("G_minus_xG"), x="G_minus_xG", y="Club", orientation="h",
             color=cs.sort_values("G_minus_xG")["G_minus_xG"].apply(lambda v: "Positive" if v >= 0 else "Negative"),
             color_discrete_map={"Positive": GREEN, "Negative": RED})
fig.update_layout(showlegend=False); fig.update_xaxes(title="Total G − xG of eligible forwards"); fig.update_yaxes(title=None)
st.plotly_chart(style_fig(fig, 520), width="stretch")
