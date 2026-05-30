
import streamlit as st
import plotly.graph_objects as go
from utils.ui_components import page_title, metric_card, card, footer
from utils.data_loader import load_modules, load_sessions
from utils.report_generator import simple_docx, simple_pdf

def render():
    modules = load_modules(); sessions = load_sessions()
    st.markdown("""
    <div class='hero'>
      <h1>Advanced Artificial Intelligence MDP Studio</h1>
      <p>A complete local learning, delivery, and demonstration platform for the GIM Advanced AI Management Development Programme for Tata Steel professionals.</p>
      <p><b>Programme Director:</b> Dr Alok Tiwari | <b>Institution:</b> Goa Institute of Management</p>
    </div>
    """, unsafe_allow_html=True)
    c = st.columns(6)
    with c[0]: metric_card("Duration", "5 Months", "Recommended version")
    with c[1]: metric_card("Sessions", "60", "3 per week")
    with c[2]: metric_card("Contact Hours", "90", "90 min/session")
    with c[3]: metric_card("Modules", "8", "Technical + strategic")
    with c[4]: metric_card("Labs", "10", "Hands-on studios")
    with c[5]: metric_card("Capstone", "1", "Industry-aligned")

    st.subheader("Learning Journey")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=list(range(1,9)), y=[1]*8, mode='markers+text', marker=dict(size=30), text=[m['module_id'] for m in modules], textposition='top center'))
    fig.update_layout(height=230, xaxis_title='Module sequence', yaxis=dict(visible=False), margin=dict(l=20,r=20,t=30,b=30))
    st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns([1.2,1])
    with col1:
        st.subheader("Executive Summary")
        st.write("The studio translates the MDP proposal into a working delivery platform: module explorer, 60-session planner, hands-on lab hub, RAG simulator, agentic AI simulator, fine-tuning planner, production AI readiness dashboard, governance tools, capstone management, assessment, feedback, and certificate generation.")
        st.write("It is designed for experienced AI practitioners and can be used by the Programme Director, faculty, MDP Office, and participants throughout the programme lifecycle.")
    with col2:
        st.subheader("Quick Actions")
        if st.button("Start Learning", use_container_width=True): st.success("Use the sidebar to open Module Explorer or Labs Studio.")
        if st.button("Open Capstone Studio", use_container_width=True): st.info("Navigate to Capstone Studio from the sidebar.")
        sections = {
            'Programme': 'Advanced Artificial Intelligence Management Development Programme',
            'Recommended Architecture': '5 months, 60 sessions, 90 contact hours, 8 modules, capstone, and on-campus immersion.',
            'Created by': 'Dr Alok Tiwari, Goa Institute of Management'
        }
        st.download_button('Download Proposal Summary (.docx)', simple_docx('Advanced AI MDP Summary', sections.items()), file_name='advanced_ai_mdp_summary.docx')
        st.download_button('Download Proposal Summary (.pdf)', simple_pdf('Advanced AI MDP Summary', sections.items()), file_name='advanced_ai_mdp_summary.pdf')

    st.subheader("Module Snapshot")
    for m in modules:
        card(f"{m['module_id']} — {m['title']}", ", ".join(m['key_topics'][:5]), badge=f"{m['sessions']} sessions | {m['hours']} hours")
    footer()
