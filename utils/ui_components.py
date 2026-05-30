
from pathlib import Path
import streamlit as st

BASE = Path(__file__).resolve().parents[1]

def inject_global_css():
    st.markdown("""
    <style>
    :root { --gim-blue:#1F2A6D; --gim-light:#EAF1FF; --gim-gold:#F4B400; --steel:#243447; }
    .block-container { padding-top: 1.4rem; padding-bottom: 2rem; }
    h1, h2, h3 { color: #1F2A6D; letter-spacing: -0.02em; }
    .stButton>button { border-radius: 10px; border: 1px solid #1F2A6D; font-weight: 600; }
    .metric-card { background: linear-gradient(135deg, #eef4ff 0%, #ffffff 100%); padding: 1rem; border:1px solid #d7e4ff; border-radius:18px; box-shadow:0 4px 14px rgba(31,42,109,.07); }
    .hero { background: linear-gradient(135deg, #1F2A6D 0%, #3454B4 70%, #00A3A3 100%); color:white; border-radius:28px; padding:2.2rem; margin-bottom:1rem; box-shadow:0 12px 28px rgba(31,42,109,.22); }
    .hero h1, .hero h2, .hero h3, .hero p { color:white !important; }
    .soft-card { background:#ffffff; border:1px solid #E5EAF5; border-radius:20px; padding:1rem 1.1rem; box-shadow:0 4px 16px rgba(0,0,0,.04); margin-bottom:.75rem; }
    .badge { display:inline-block; background:#EAF1FF; color:#1F2A6D; border:1px solid #cbd9ff; border-radius:999px; padding:.25rem .65rem; font-weight:700; font-size:.85rem; margin:.1rem; }
    .small-muted { color:#5b6472; font-size:.9rem; }
    footer { visibility: hidden; }
    .footer-note { color:#6b7280; text-align:center; font-size:.85rem; padding:1rem 0; }
    div[data-testid="stDataFrame"] { font-size: 0.95rem; }
    </style>
    """, unsafe_allow_html=True)

def sidebar_brand():
    logo = BASE / "assets" / "gim_logo.png"
    if logo.exists():
        st.image(str(logo), width=110)
    st.markdown("### Advanced AI MDP Studio")
    st.caption("Goa Institute of Management")
    st.divider()

def page_title(title, subtitle=None):
    st.markdown(f"# {title}")
    if subtitle:
        st.markdown(f"<p class='small-muted'>{subtitle}</p>", unsafe_allow_html=True)

def metric_card(label, value, note=""):
    st.markdown(f"<div class='metric-card'><div class='small-muted'>{label}</div><h2>{value}</h2><p>{note}</p></div>", unsafe_allow_html=True)

def info_badge(text):
    st.markdown(f"<span class='badge'>{text}</span>", unsafe_allow_html=True)

def card(title, body, badge=None):
    b = f"<span class='badge'>{badge}</span>" if badge else ""
    st.markdown(f"<div class='soft-card'>{b}<h3>{title}</h3><p>{body}</p></div>", unsafe_allow_html=True)

def footer():
    st.markdown("<div class='footer-note'>Goa Institute of Management | Advanced AI MDP | Created by Dr Alok Tiwari</div>", unsafe_allow_html=True)
