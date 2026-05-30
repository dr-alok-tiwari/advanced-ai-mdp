
import streamlit as st
from datetime import date
from utils.ui_components import page_title, footer
from utils.certificate_utils import certificate_pdf

def render():
    page_title("Certificate Generator", "Generate a GIM-style certificate of completion for eligible participants.")
    c1,c2 = st.columns(2)
    name = c1.text_input('Participant name','Participant Demo')
    programme = c2.text_input('Programme title','Advanced Artificial Intelligence Management Development Programme')
    completion = c1.date_input('Completion date', value=date.today())
    attendance = c2.slider('Attendance %',0,100,86)
    capstone = st.text_input('Capstone title','Industrial RAG Assistant for Maintenance Knowledge Retrieval')
    cert_id = st.text_input('Certificate ID','GIM-AI-MDP-2026-001')
    pdf = certificate_pdf(name, programme, str(completion), attendance, capstone, cert_id)
    st.download_button('Download Certificate PDF', pdf, file_name=f"certificate_{cert_id}.pdf")
    if attendance < 75:
        st.warning('Attendance below 75%; certificate eligibility may require review.')
    else:
        st.success('Certificate eligibility condition satisfied based on attendance threshold.')
    footer()
