
import streamlit as st
from utils.ui_components import page_title, footer
from utils.data_loader import load_capstones, load_rubric
from utils.pdf_docx_exporter import build_report

def render():
    page_title("Capstone Studio", "Problem selection, team canvas, milestone tracker, rubric, brief generator, and presentation outline.")
    themes = load_capstones(); rubric = load_rubric()
    st.subheader("Capstone Themes")
    st.dataframe(themes, use_container_width=True, hide_index=True)
    st.subheader("Team and Problem Canvas")
    c1,c2 = st.columns(2)
    team = c1.text_input('Team name','Team Kalinganagar AI')
    lead = c2.text_input('Project lead','Participant 01')
    theme = st.selectbox('Select theme', themes.theme.tolist())
    problem = st.text_area('Problem statement','Design an AI system that helps engineers retrieve and interpret relevant maintenance knowledge with traceable sources.')
    data = st.text_area('Data plan','Synthetic technical notes by default; sanitised internal documents only after approval.')
    st.subheader("Milestone Tracker")
    milestones = ['Week 15: Problem definition','Week 16: Architecture review','Week 17: Midpoint demo','Week 18: Evaluation sprint','Week 19: Final report','Week 20 + immersion: Final presentation']
    completed=[m for m in milestones if st.checkbox(m)]
    st.progress(len(completed)/len(milestones))
    with st.expander('Capstone Rubric'):
        st.dataframe(rubric, use_container_width=True, hide_index=True)
    fields = {'Team':team,'Project lead':lead,'Theme':theme,'Problem statement':problem,'Data plan':data,'Milestones completed':', '.join(completed)}
    st.download_button('Generate Capstone Brief (.docx)', build_report('Capstone Project Brief', fields, 'docx'), file_name='capstone_brief.docx')
    st.download_button('Generate Presentation Outline (.pdf)', build_report('Capstone Presentation Outline', fields, 'pdf'), file_name='capstone_outline.pdf')
    footer()
