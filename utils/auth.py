
import json
from pathlib import Path
import streamlit as st

DATA = Path(__file__).resolve().parents[1] / "data"

def init_auth():
    st.session_state.setdefault("authenticated", False)
    st.session_state.setdefault("username", None)
    st.session_state.setdefault("role", None)
    st.session_state.setdefault("name", None)

def load_users():
    with open(DATA / "users.json", "r", encoding="utf-8") as f:
        return json.load(f)

def verify(username, password):
    users = load_users()
    if username in users and users[username]["password"] == password:
        return users[username]
    return None

def require_login():
    return bool(st.session_state.get("authenticated"))

def login_box():
    from utils.ui_components import inject_global_css
    inject_global_css()
    c1, c2, c3 = st.columns([1,1.4,1])
    with c2:
        st.image(str(Path(__file__).resolve().parents[1] / "assets" / "gim_logo.png"), width=140)
        st.markdown("# Advanced AI MDP Studio")
        st.markdown("A local Streamlit learning and delivery studio for the GIM Advanced Artificial Intelligence MDP.")
        with st.form("login_form"):
            username = st.text_input("Username", value="director")
            password = st.text_input("Password", value="gim@director", type="password")
            submitted = st.form_submit_button("Login", use_container_width=True)
        if submitted:
            user = verify(username.strip(), password)
            if user:
                st.session_state.authenticated = True
                st.session_state.username = username.strip()
                st.session_state.role = user["role"]
                st.session_state.name = user.get("name", username)
                st.rerun()
            else:
                st.error("Invalid username or password.")
        with st.expander("Sample login credentials"):
            st.code("director / gim@director\nfaculty / gim@faculty\nmdp / gim@office\nparticipant / gim@learn")

def logout_button():
    if st.button("Logout", use_container_width=True):
        for k in ["authenticated", "username", "role", "name"]:
            st.session_state.pop(k, None)
        st.rerun()
