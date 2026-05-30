
import streamlit as st
from utils.ui_components import page_title, footer
from utils.pdf_docx_exporter import build_report

def render():
    page_title("Fine-Tuning and Alignment Planner", "Interactive decision tree and experiment planner for LoRA/QLoRA, SFT, DPO, and compute estimation.")
    st.subheader("Decision Tree")
    need = st.selectbox("What is the primary need?", ['Need updated/domain knowledge','Need style/format consistency','Need new task behaviour','Need safer/preferred responses','Need private document Q&A'])
    if need in ['Need updated/domain knowledge','Need private document Q&A']:
        rec = 'Use RAG first. Fine-tune only if retrieval is insufficient or domain language requires adaptation.'
    elif need == 'Need style/format consistency': rec = 'Use prompt engineering and system prompts first; consider fine-tuning for scale and consistency.'
    elif need == 'Need safer/preferred responses': rec = 'Use alignment workflow: SFT + DPO/preference optimisation and red-team evaluation.'
    else: rec = 'Plan SFT/LoRA after defining a clean instruction dataset and evaluation set.'
    st.success(rec)
    st.subheader("Training Configuration")
    c1,c2,c3 = st.columns(3)
    base_model = c1.selectbox("Base model", ['Llama-3-8B','Mistral-7B','Phi-3-mini','Gemma-7B'])
    dataset_size = c2.number_input("Dataset size", 100, 200000, 5000, 100)
    epochs = c3.slider("Epochs", 1, 10, 3)
    lr = st.select_slider("Learning rate", options=['1e-5','2e-5','5e-5','1e-4','2e-4'], value='2e-4')
    batch = st.slider("Batch size", 1, 64, 8)
    gpu_hours = round((dataset_size/5000) * epochs * (8/batch), 2)
    st.metric("Estimated relative GPU hours", gpu_hours)
    risks = ['Poor data quality','Overfitting','Catastrophic forgetting','Unsafe outputs','Evaluation mismatch','Data leakage']
    st.subheader("Risk Checklist")
    selected = []
    for r in risks:
        if st.checkbox(r, value=True): selected.append(r)
    fields = {'Base model':base_model,'Dataset size':dataset_size,'Epochs':epochs,'Learning rate':lr,'Batch size':batch,'Relative GPU hours':gpu_hours,'Risks':', '.join(selected),'Recommendation':rec}
    c1,c2 = st.columns(2)
    c1.download_button('Download Experiment Plan (.pdf)', build_report('Fine-Tuning Experiment Plan', fields, 'pdf'), file_name='fine_tuning_plan.pdf')
    c2.download_button('Download Experiment Plan (.docx)', build_report('Fine-Tuning Experiment Plan', fields, 'docx'), file_name='fine_tuning_plan.docx')
    footer()
