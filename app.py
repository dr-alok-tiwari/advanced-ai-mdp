
import importlib
from pathlib import Path
import streamlit as st
from utils.auth import init_auth, login_box, logout_button, require_login
from utils.ui_components import inject_global_css, sidebar_brand, page_title, info_badge

st.set_page_config(
    page_title="Advanced AI MDP Studio | GIM",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_global_css()
init_auth()

if not require_login():
    login_box()
    st.stop()

ROLE = st.session_state.get("role", "Participant")
NAME = st.session_state.get("name", "User")

PAGES = [
    ("Home", "pages.home", ["Programme Director", "Faculty", "MDP Office", "Participant"]),
    ("Programme Overview", "pages.programme_overview", ["Programme Director", "Faculty", "MDP Office", "Participant"]),
    ("Module Explorer", "pages.module_explorer", ["Programme Director", "Faculty", "Participant"]),
    ("60-Session Planner", "pages.session_planner", ["Programme Director", "Faculty", "MDP Office", "Participant"]),
    ("Learning Dashboard", "pages.learning_dashboard", ["Programme Director", "Faculty", "MDP Office", "Participant"]),
    ("Labs Studio", "pages.labs_studio", ["Programme Director", "Faculty", "Participant"]),
    ("RAG Demo Studio", "pages.rag_demo", ["Programme Director", "Faculty", "Participant"]),
    ("Agentic AI Demo", "pages.agentic_ai_demo", ["Programme Director", "Faculty", "Participant"]),
    ("Fine-Tuning Planner", "pages.fine_tuning_planner", ["Programme Director", "Faculty", "Participant"]),
    ("Production AI Simulator", "pages.production_ai_simulator", ["Programme Director", "Faculty", "Participant"]),
    ("Governance Studio", "pages.governance_studio", ["Programme Director", "Faculty", "Participant"]),
    ("Capstone Studio", "pages.capstone_studio", ["Programme Director", "Faculty", "Participant"]),
    ("Assessment Center", "pages.assessment_center", ["Programme Director", "Faculty", "Participant"]),
    ("Feedback Center", "pages.feedback_center", ["Programme Director", "Faculty", "MDP Office", "Participant"]),
    ("Certificate Generator", "pages.certificate_generator", ["Programme Director", "MDP Office", "Participant"]),
    ("Admin Panel", "pages.admin_panel", ["Programme Director", "MDP Office"]),
]

with st.sidebar:
    sidebar_brand()
    st.markdown(f"**Signed in as:** {NAME}")
    info_badge(ROLE)
    available = [(label, mod) for label, mod, roles in PAGES if ROLE in roles]
    page = st.radio("Navigate", [p[0] for p in available], label_visibility="collapsed")
    st.divider()
    st.caption("Local demo credentials are available on the login screen. Data is stored locally in CSV/JSON files.")
    logout_button()

module_name = dict(available)[page]
mod = importlib.import_module(module_name)
mod.render()
