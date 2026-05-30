
import json
import streamlit as st
from pathlib import Path
from utils.ui_components import page_title, footer
from utils.data_loader import load_modules, load_sessions, load_participants
from utils.report_generator import simple_docx

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / 'data'

def render():
    page_title("Admin Panel", "Local administration for modules, sessions, participants, exports, and client-ready reports.")
    tabs = st.tabs(['Modules','Sessions','Participants','Reports','Data Files'])
    with tabs[0]:
        modules=load_modules()
        st.json(modules[:2])
        st.info('Edit programme_modules.json directly for persistent module-level changes in this demo package.')
    with tabs[1]:
        st.dataframe(load_sessions(), use_container_width=True, hide_index=True, height=420)
    with tabs[2]:
        df=load_participants()
        edited=st.data_editor(df, use_container_width=True, num_rows='dynamic')
        if st.button('Save participant edits to CSV'):
            edited.to_csv(DATA/'sample_participants.csv', index=False)
            st.success('Saved locally. Refresh cache/restart app to reload changes.')
    with tabs[3]:
        sections=[('Programme','Advanced Artificial Intelligence MDP'),('Status','Demo progress report generated locally.'),('Next steps','Confirm client calendar, participant list, delivery mode, and capstone data access.')]
        st.download_button('Generate Client Progress Summary (.docx)', simple_docx('Client Progress Summary', sections), file_name='client_progress_summary.docx')
    with tabs[4]:
        for p in DATA.glob('*'):
            st.write(p.name)
    footer()
