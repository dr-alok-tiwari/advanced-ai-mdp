
import streamlit as st
import pandas as pd
import plotly.express as px
from utils.ui_components import page_title, card, footer
from utils.data_loader import load_modules, load_tools

def render():
    page_title("Programme Overview", "Rationale, participant profile, learning outcomes, architecture options, and recommended design.")
    st.info("Recommended version: 5 months, 60 sessions, 90 contact hours, 3 sessions per week, one 90-minute session per day between Monday and Friday.")
    tabs = st.tabs(["Need Analysis", "Learning Outcomes", "Architecture", "Tools"])
    with tabs[0]:
        st.subheader("Client Need and Capability Gap")
        st.write("The programme addresses advanced AI needs for practising AI professionals: Generative AI, RAG, Agentic AI, LLM fine-tuning and alignment, LLM customisation, and production-ready AI systems. GIM adds governance and AI leadership to make the programme implementation-ready.")
        gaps = ["Moving from model-building to system-building", "Reliable RAG for industrial knowledge retrieval", "Agentic workflows with human checkpoints", "LLM evaluation beyond informal testing", "Governance, privacy, documentation, and incident response", "Communication of AI risks and value to leadership"]
        for g in gaps: st.markdown(f"- {g}")
    with tabs[1]:
        cols = st.columns(4)
        outcomes = {
            'Knowledge':['Transformer architecture','RAG variants','RLHF/DPO/PEFT','AI governance frameworks'],
            'Skill':['Build RAG pipelines','Design agents','Plan LoRA/QLoRA','Deploy APIs'],
            'Application':['Knowledge assistant','Quality investigation agent','Monitoring dashboard','Fine-tuned model plan'],
            'Leadership':['AI project governance','Executive communication','Build-vs-buy choices','AI ROI thinking']
        }
        for c,(k,items) in zip(cols, outcomes.items()):
            with c:
                st.markdown(f"### {k}")
                for item in items: st.markdown(f"- {item}")
    with tabs[2]:
        df = pd.DataFrame([
            ['4 Months',17,48,72,'3 days','Tight timeline; technical focus'],
            ['5 Months',22,60,90,'5 days','Recommended: balanced depth + capstone'],
            ['6 Months',26,72,108,'5 days','Maximum depth + leadership track'],
        ], columns=['Option','Weeks','Sessions','Contact Hours','Immersion','Best For'])
        st.dataframe(df, use_container_width=True, hide_index=True)
        fig = px.bar(df, x='Option', y='Contact Hours', text='Sessions', title='Programme Option Comparison')
        st.plotly_chart(fig, use_container_width=True)
    with tabs[3]:
        st.dataframe(load_tools(), use_container_width=True, hide_index=True)
    footer()
