
import streamlit as st
from utils.ui_components import page_title, footer

def render():
    page_title("Agentic AI Demo Studio", "No-API simulator for single-agent, planner-executor, tool-use, and human-in-the-loop workflows.")
    use_case = st.selectbox("Industrial use case", ['Maintenance Assistant','Quality Anomaly Investigation','Procurement Intelligence Assistant','Safety Incident Summarisation'])
    workflow = st.radio("Workflow", ['Single Agent','Planner-Executor','Human-in-the-Loop'])
    task = st.text_area("Task", f"Investigate the {use_case.lower()} scenario and recommend next actions.")
    tools = st.multiselect("Simulated tools", ['Calculator','Document Search','Summary Generator','Risk Checker'], default=['Document Search','Summary Generator','Risk Checker'])
    if st.button("Run simulated agent trace"):
        st.subheader("Agent Trace")
        steps = [
            ('Observe', f'Received task: {task[:120]}'),
            ('Plan', f'Selected {workflow} workflow and tools: {", ".join(tools)}'),
            ('Retrieve', 'Search relevant documents, logs, and checklists.'),
            ('Reason', 'Compare evidence, identify missing information, and assess risk.'),
            ('Human checkpoint', 'Pause for human review if operational risk is medium or high.' if workflow=='Human-in-the-Loop' else 'No mandatory pause configured.'),
            ('Draft output', 'Generate action-oriented recommendation with assumptions and uncertainty.'),
        ]
        for name, desc in steps:
            st.markdown(f"**{name}:** {desc}")
        st.warning("Failure modes to watch: hallucinated tool calls, infinite loops, weak escalation logic, context overflow, and unverified recommendations.")
    st.subheader("Design Checklist")
    for item in ['Clear goal','Tool permission boundaries','Memory policy','Escalation trigger','Stop condition','Audit log','Human review path']:
        st.checkbox(item)
    footer()
