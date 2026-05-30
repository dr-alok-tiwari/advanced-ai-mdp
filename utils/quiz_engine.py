
import streamlit as st

def render_quiz(module_id, questions):
    score = 0
    total = len(questions)
    answers = {}
    for i, q in enumerate(questions, start=1):
        st.markdown(f"**Q{i}. {q['question']}**")
        ans = st.radio("Choose one", q['options'], key=f"{module_id}_{i}", label_visibility="collapsed")
        selected = q['options'].index(ans)
        answers[i] = selected
        if st.button(f"Reveal answer for Q{i}", key=f"reveal_{module_id}_{i}"):
            if selected == q['answer']:
                st.success("Correct.")
            else:
                st.warning(f"Suggested answer: {q['options'][q['answer']]}")
            st.info(q['explanation'])
        if selected == q['answer']:
            score += 1
        st.divider()
    st.metric("Current score", f"{score}/{total}")
    return score, total
