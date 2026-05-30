
import streamlit as st
import plotly.express as px
from utils.ui_components import page_title, footer
from utils.data_loader import load_participants
from utils.progress_tracker import get_completed

def render():
    page_title("Learning Dashboard", "Sample cohort progress, attendance, quiz scores, lab submissions, capstone status, and certificate eligibility.")
    df = load_participants()
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Participants", len(df))
    c2.metric("Avg Attendance", f"{df.attendance_pct.mean():.1f}%")
    c3.metric("Avg Quiz", f"{df.quiz_avg.mean():.1f}%")
    c4.metric("Eligible", f"{(df.certificate_eligible=='Yes').sum()}/{len(df)}")
    st.plotly_chart(px.histogram(df, x='attendance_pct', nbins=10, title='Attendance Distribution'), use_container_width=True)
    st.plotly_chart(px.bar(df, x='participant_id', y='sessions_completed', color='capstone_status', title='Participant Progress'), use_container_width=True)
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.subheader("Your Local Completion Markers")
    completed = get_completed(st.session_state.get('username','demo'))
    st.write(completed if completed else "No local completion markers yet.")
    footer()
