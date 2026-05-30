
import streamlit as st
from utils.ui_components import page_title, footer
from utils.data_loader import load_sessions
from utils.report_generator import dataframe_to_csv_bytes, simple_docx, simple_pdf

def render():
    page_title("60-Session Planner", "Filter the complete week-by-week delivery plan by module, week, tool, method, or keyword.")
    df = load_sessions()
    col1,col2,col3 = st.columns(3)
    module = col1.selectbox("Module", ['All'] + sorted(df.module_id.unique().tolist()))
    week = col2.selectbox("Week", ['All'] + sorted(df.week.unique().tolist()))
    method = col3.selectbox("Teaching method", ['All'] + sorted(df.teaching_method.unique().tolist()))
    keyword = st.text_input("Search keyword")
    out = df.copy()
    if module != 'All': out = out[out.module_id == module]
    if week != 'All': out = out[out.week == week]
    if method != 'All': out = out[out.teaching_method == method]
    if keyword:
        mask = out.apply(lambda r: keyword.lower() in ' '.join(map(str,r.values)).lower(), axis=1)
        out = out[mask]
    st.dataframe(out, use_container_width=True, hide_index=True, height=520)
    c1,c2,c3 = st.columns(3)
    c1.download_button("Download CSV", dataframe_to_csv_bytes(out), file_name="advanced_ai_session_plan.csv")
    sections = [("Session Plan", out.to_string(index=False))]
    c2.download_button("Download Word", simple_docx("Advanced AI MDP Session Plan", sections), file_name="advanced_ai_session_plan.docx")
    c3.download_button("Download PDF", simple_pdf("Advanced AI MDP Session Plan", sections), file_name="advanced_ai_session_plan.pdf")
    footer()
