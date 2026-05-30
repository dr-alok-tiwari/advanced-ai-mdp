
import streamlit as st
from utils.ui_components import page_title, footer
from utils.pdf_docx_exporter import build_report

def render():
    page_title("Governance Studio", "Model card, system card, risk assessment, privacy checklist, human review pathway, and incident response templates.")
    tabs = st.tabs(['Model Card','Risk Assessment','Privacy & Fairness','Incident Response','Downloads'])
    fields = {}
    with tabs[0]:
        fields['System name'] = st.text_input('System name','Industrial RAG Assistant')
        fields['Intended use'] = st.text_area('Intended use','Retrieve and summarise relevant technical procedures for trained employees.')
        fields['Limitations'] = st.text_area('Limitations','Not a substitute for safety-critical engineering approval. Human validation required.')
        fields['Users'] = st.text_input('Intended users','AI practitioners, engineers, trained supervisors')
    with tabs[1]:
        likelihood = st.selectbox('Risk likelihood',['Low','Medium','High'])
        impact = st.selectbox('Risk impact',['Low','Medium','High'])
        fields['Risk rating'] = f'{likelihood} likelihood / {impact} impact'
        fields['Mitigation'] = st.text_area('Mitigation plan','Human review, logging, access control, retrieval citations, red-team testing, rollback process.')
    with tabs[2]:
        checks = ['Data minimisation','Access control','PII review','Bias/fairness review','Documentation','Appeal/escalation path','Audit logging']
        selected=[c for c in checks if st.checkbox(c, value=True)]
        fields['Governance checks'] = ', '.join(selected)
    with tabs[3]:
        fields['Incident trigger'] = st.text_area('Incident trigger','High-risk hallucination, unsafe recommendation, data leakage, biased output, or repeated retrieval failure.')
        fields['Response steps'] = st.text_area('Response steps','Pause system, notify owner, preserve logs, triage severity, rollback if needed, document corrective action.')
    with tabs[4]:
        st.download_button('Download Governance Report (.pdf)', build_report('AI Governance Report', fields, 'pdf'), file_name='governance_report.pdf')
        st.download_button('Download Governance Report (.docx)', build_report('AI Governance Report', fields, 'docx'), file_name='governance_report.docx')
    footer()
