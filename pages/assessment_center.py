
import streamlit as st
from utils.ui_components import page_title, footer
from utils.data_loader import load_quiz_bank, load_modules, load_rubric
from utils.quiz_engine import render_quiz
from utils.report_generator import simple_docx

def render():
    page_title("Assessment Center", "Module-wise quizzes, case questions, reveal-answer explanations, rubrics, and exportable reports.")
    modules = load_modules(); bank = load_quiz_bank()
    labels = [f"{m['module_id']} — {m['title']}" for m in modules]
    selected = st.selectbox('Module quiz', labels)
    mid = selected.split(' ')[0]
    with st.expander('Quiz instructions', expanded=True):
        st.write('Each module includes 15 MCQs with answers and explanations. Use reveal buttons one by one during class or self-study.')
    score,total = render_quiz(mid, bank[mid])
    st.subheader('Rubrics')
    st.dataframe(load_rubric(), use_container_width=True, hide_index=True)
    sections=[('Module', selected), ('Score', f'{score}/{total}'), ('Note', 'This is a local demo score. Integrate with participant IDs for formal assessment.')]
    st.download_button('Export Assessment Report (.docx)', simple_docx('Assessment Report', sections), file_name='assessment_report.docx')
    footer()
