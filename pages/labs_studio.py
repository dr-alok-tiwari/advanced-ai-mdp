
import streamlit as st
from utils.ui_components import page_title, footer
from utils.report_generator import simple_docx, simple_pdf
from utils.progress_tracker import mark_complete

LABS = [
("LLM Benchmarking Lab","Compare three open-source LLMs on five industrial task categories.","Ollama, Colab, Python","Document model behaviour, failure modes, and use-case fit."),
("Naive RAG Pipeline Lab","Build end-to-end RAG on a synthetic technical corpus.","Python, TF-IDF/FAISS","Working prototype with retrieved context and answer trace."),
("Advanced RAG with RAGAS Lab","Compare chunking, hybrid retrieval, and reranking.","LangChain, ChromaDB, RAGAS","RAG evaluation scorecard."),
("Agent Design Lab","Build a single-agent planner with calculator and document search.","Python simulation","Agent trace and failure mode notes."),
("Multi-Agent Workflow Lab","Create planner-executor workflow with human approval.","LangGraph/Simulation","Two-agent process map."),
("LoRA Fine-Tuning Planning Lab","Plan LoRA/QLoRA setup without needing GPU.","PEFT, Colab planning","Experiment plan and compute estimate."),
("DPO Alignment Planning Lab","Design preference data and DPO evaluation.","TRL planning","Alignment protocol."),
("Production Deployment Lab","Deploy AI service architecture using FastAPI and Docker checklist.","FastAPI, Docker","Deployment blueprint."),
("Monitoring and Evaluation Lab","Create quality, latency, and drift monitoring plan.","MLflow, dashboards","Monitoring scorecard."),
("Responsible AI Audit Lab","Complete model card and risk assessment.","Templates","Governance report."),
]

def starter_code(lab):
    return f"""# Starter code for {lab}\nimport pandas as pd\n\n# 1. Load or create synthetic data\n# 2. Define objective\n# 3. Build baseline workflow\n# 4. Evaluate failure modes\n# 5. Write managerial interpretation\n"""

def render():
    page_title("Labs Studio", "Ten hands-on labs with objectives, business context, tools, steps, code, mistakes, and downloadable worksheets.")
    selected = st.selectbox("Select lab", [x[0] for x in LABS])
    lab = next(x for x in LABS if x[0] == selected)
    st.markdown(f"## {lab[0]}")
    st.write(lab[1])
    tabs = st.tabs(["Objective", "Business Context", "Step-by-Step", "Starter Code", "Mistakes", "Reflection", "Downloads"])
    with tabs[0]: st.success(lab[1]); st.write(f"Required tools: {lab[2]}")
    with tabs[1]: st.write("Use a steel/manufacturing-inspired scenario. The goal is not only technical output but also a decision-ready interpretation for stakeholders.")
    with tabs[2]:
        for i, step in enumerate(["Clarify the decision/use case", "Load or inspect data/documents", "Build a baseline workflow", "Evaluate quality and failure modes", "Write a one-page decision memo"], start=1):
            st.markdown(f"**Step {i}:** {step}")
    with tabs[3]: st.code(starter_code(lab[0]), language='python')
    with tabs[4]:
        for x in ["Starting with tools before defining business decision", "Ignoring failure cases", "Reporting only accuracy or demo success", "No governance or rollback plan"]: st.markdown(f"- {x}")
    with tabs[5]: st.text_area("Reflection", f"What did this lab reveal about deploying {lab[0]} in a real industrial setting?", height=120)
    with tabs[6]:
        sections=[("Lab Objective", lab[1]), ("Tools", lab[2]), ("Expected Output", lab[3]), ("Steps", ["Clarify decision", "Build baseline", "Evaluate", "Reflect"])]
        st.download_button("Download Worksheet (.docx)", simple_docx(lab[0], sections), file_name=f"{lab[0].replace(' ','_')}.docx")
        st.download_button("Download Worksheet (.pdf)", simple_pdf(lab[0], sections), file_name=f"{lab[0].replace(' ','_')}.pdf")
    if st.button("Mark lab as complete"):
        mark_complete(st.session_state.get('username','demo'), f"lab_{selected}")
        st.success("Marked as complete locally.")
    footer()
