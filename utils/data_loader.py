
from pathlib import Path
import json
import pandas as pd
import streamlit as st
BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data"

@st.cache_data(show_spinner=False)
def load_modules():
    return json.load(open(DATA / "programme_modules.json", "r", encoding="utf-8"))

@st.cache_data(show_spinner=False)
def load_sessions():
    return pd.read_csv(DATA / "session_plan.csv")

@st.cache_data(show_spinner=False)
def load_tools():
    return pd.read_csv(DATA / "tools_stack.csv")

@st.cache_data(show_spinner=False)
def load_rubric():
    return pd.read_csv(DATA / "assessment_rubric.csv")

@st.cache_data(show_spinner=False)
def load_capstones():
    return pd.read_csv(DATA / "capstone_themes.csv")

@st.cache_data(show_spinner=False)
def load_quiz_bank():
    return json.load(open(DATA / "quiz_bank.json", "r", encoding="utf-8"))

@st.cache_data(show_spinner=False)
def load_participants():
    return pd.read_csv(DATA / "sample_participants.csv")

@st.cache_data(show_spinner=False)
def load_feedback():
    return pd.read_csv(DATA / "sample_feedback.csv")

def read_synthetic_documents():
    docs = {}
    folder = DATA / "synthetic_industrial_documents"
    for p in folder.glob("*.txt"):
        docs[p.name] = p.read_text(encoding="utf-8")
    return docs
