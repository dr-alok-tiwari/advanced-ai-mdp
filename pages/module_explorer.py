
import streamlit as st
from utils.ui_components import page_title, info_badge, footer
from utils.data_loader import load_modules
from utils.report_generator import simple_docx, simple_pdf
from utils.progress_tracker import mark_complete

def render():
    page_title("Module Explorer", "Interactive module cards with objectives, topics, tools, activities, outputs, and downloadable briefs.")
    modules = load_modules()
    labels = [f"{m['module_id']} — {m['title']}" for m in modules]
    selected = st.selectbox("Select a module", labels)
    m = modules[labels.index(selected)]
    c1,c2,c3 = st.columns(3)
    c1.metric("Duration", f"{m['duration_weeks']} weeks")
    c2.metric("Sessions", m['sessions'])
    c3.metric("Hours", m['hours'])
    st.markdown(f"## {m['title']}")
    tabs = st.tabs(["Objectives", "Topics", "Hands-on", "Tools", "Expected Outputs", "Reflection"])
    with tabs[0]:
        for x in m['learning_objectives']: st.markdown(f"- {x}")
    with tabs[1]:
        for x in m['key_topics']: info_badge(x)
    with tabs[2]:
        for x in m['hands_on']: st.markdown(f"- {x}")
    with tabs[3]:
        for x in m['tools']: info_badge(x)
    with tabs[4]:
        for x in m['expected_outputs']: st.markdown(f"- {x}")
    with tabs[5]:
        st.text_area("Reflection prompt", f"How can {m['title']} improve a real decision, workflow, or AI system in an industrial organisation?", height=120)
        if st.button("Mark module as reviewed"):
            mark_complete(st.session_state.get('username','demo'), f"module_{m['module_id']}")
            st.success("Marked as reviewed locally.")
    sections = [("Learning Objectives", m['learning_objectives']), ("Key Topics", m['key_topics']), ("Hands-on Activities", m['hands_on']), ("Tools", m['tools']), ("Expected Outputs", m['expected_outputs'])]
    col1,col2 = st.columns(2)
    col1.download_button("Download Module Brief (.docx)", simple_docx(m['title'], sections), file_name=f"{m['module_id']}_brief.docx")
    col2.download_button("Download Module Brief (.pdf)", simple_pdf(m['title'], sections), file_name=f"{m['module_id']}_brief.pdf")
    footer()
