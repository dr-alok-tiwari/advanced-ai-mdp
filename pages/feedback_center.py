
import streamlit as st
import plotly.express as px
from utils.ui_components import page_title, footer
from utils.data_loader import load_feedback
from utils.pdf_docx_exporter import build_report

def render():
    page_title("Feedback Center", "Module, session, mid-programme, post-programme, and manager feedback with sample dashboards.")
    tabs = st.tabs(['Submit Feedback','Feedback Dashboard','Impact Evaluation'])
    fields={}
    with tabs[0]:
        fields['Feedback type'] = st.selectbox('Feedback type',['Module feedback','Session feedback','Mid-programme feedback','Post-programme feedback','Manager feedback'])
        fields['Rating'] = st.slider('Overall rating',1,5,4)
        fields['Most valuable element'] = st.text_area('Most valuable element','Hands-on labs and capstone mentoring.')
        fields['Improvement suggestion'] = st.text_area('Improvement suggestion','More examples from real industrial workflows.')
        if st.button('Save feedback locally (demo)'): st.success('Feedback captured for this session demo.')
    with tabs[1]:
        df=load_feedback()
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.plotly_chart(px.line(df.groupby('week', as_index=False)[['clarity','hands_on_usefulness','overall']].mean(), x='week', y=['clarity','hands_on_usefulness','overall'], title='Average Feedback by Week'), use_container_width=True)
        st.plotly_chart(px.box(df, x='module_id', y='overall', title='Module Feedback Distribution'), use_container_width=True)
    with tabs[2]:
        fields['Applied skill'] = st.text_area('Which programme skills have been applied?','RAG evaluation, prompt design, production readiness, and governance documentation.')
        fields['Manager observation'] = st.text_area('Manager observation','Team member is more structured in AI project planning and risk communication.')
        st.download_button('Download Feedback Summary (.pdf)', build_report('Feedback and Impact Summary', fields, 'pdf'), file_name='feedback_summary.pdf')
    footer()
