"""Look and feel: dark navy + purple, green/red for finishing."""
import streamlit as st

BG, CARD, BORDER = "#0A0E1F", "#121835", "#232A52"
PURPLE, GREEN, RED, MUTED = "#8B5CF6", "#22C55E", "#EF4444", "#9AA3C7"


def inject_css():
    st.markdown(f"""
    <style>
    .block-container {{ padding-top: 2rem; max-width: 1250px; }}
    h1, h2, h3 {{ letter-spacing: -0.02em; }}
    [data-testid="stSidebar"] {{ background: {CARD}; border-right: 1px solid {BORDER}; }}
    .hero {{ background: linear-gradient(135deg, #1b1450 0%, {CARD} 60%);
             border: 1px solid {BORDER}; border-radius: 16px; padding: 1.6rem 1.8rem; margin-bottom: 1.2rem; }}
    .hero h1 {{ margin: 0 0 .3rem 0; font-size: 2rem; }}
    .hero p {{ margin: 0; color: {MUTED}; }}
    .kpi {{ background: {CARD}; border: 1px solid {BORDER}; border-top: 3px solid {PURPLE};
            border-radius: 12px; padding: 1rem 1.1rem; height: 100%; }}
    .kpi .label {{ color: {MUTED}; font-size: .78rem; text-transform: uppercase; letter-spacing: .08em; }}
    .kpi .value {{ font-size: 1.9rem; font-weight: 700; margin-top: .2rem; }}
    .kpi .sub {{ color: {MUTED}; font-size: .78rem; margin-top: .1rem; }}
    .pos {{ color: {GREEN}; }} .neg {{ color: {RED}; }}
    .note {{ background: {CARD}; border-left: 4px solid {PURPLE}; border-radius: 8px;
             padding: .9rem 1.1rem; color: #D9DCF0; margin: .6rem 0 1rem 0; }}
    .tag {{ display:inline-block; padding: .15rem .6rem; border-radius: 999px; font-size: .72rem;
            font-weight: 600; border: 1px solid {PURPLE}; color: #C4B5FD; }}
    .tag.actual {{ border-color: {GREEN}; color: {GREEN}; }}
    </style>""", unsafe_allow_html=True)


def hero(title: str, subtitle: str):
    st.markdown(f'<div class="hero"><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)


def kpi(label: str, value: str, sub: str = "", css: str = ""):
    st.markdown(f'<div class="kpi"><div class="label">{label}</div>'
                f'<div class="value {css}">{value}</div><div class="sub">{sub}</div></div>',
                unsafe_allow_html=True)


def note(text: str):
    st.markdown(f'<div class="note">{text}</div>', unsafe_allow_html=True)


def style_fig(fig, height=420):
    fig.update_layout(
        height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#E6E8F5"), margin=dict(l=10, r=10, t=50, b=10),
        legend=dict(orientation="h", y=-0.2), hoverlabel=dict(bgcolor=CARD))
    fig.update_xaxes(gridcolor=BORDER, zerolinecolor=BORDER)
    fig.update_yaxes(gridcolor=BORDER, zerolinecolor=BORDER)
    return fig


def sign_class(v: float) -> str:
    return "pos" if v > 0 else "neg" if v < 0 else ""
