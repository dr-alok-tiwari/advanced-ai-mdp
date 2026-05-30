
import re
import streamlit as st
from utils.ui_components import page_title, footer
from utils.data_loader import read_synthetic_documents

def read_uploaded(uploaded):
    if uploaded is None: return ""
    name = uploaded.name.lower()
    data = uploaded.read()
    try:
        if name.endswith('.pdf'):
            try:
                from pypdf import PdfReader
            except Exception:
                from PyPDF2 import PdfReader
            import io
            reader = PdfReader(io.BytesIO(data))
            return "\n".join([p.extract_text() or "" for p in reader.pages])
        return data.decode('utf-8', errors='ignore')
    except Exception as e:
        st.warning(f"Could not parse upload: {e}")
        return ""

def chunk_text(text, mode, size=700):
    text = re.sub(r'\s+', ' ', text).strip()
    if mode == 'Paragraph-based':
        return [x.strip() for x in re.split(r'(?<=[.!?])\s+', text) if len(x.strip()) > 40]
    return [text[i:i+size] for i in range(0, len(text), size) if text[i:i+size].strip()]

def retrieve(chunks, query, k=3):
    if not chunks or not query: return []
    try:
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.metrics.pairwise import cosine_similarity
        vec = TfidfVectorizer(stop_words='english')
        X = vec.fit_transform(chunks + [query])
        sims = cosine_similarity(X[-1], X[:-1]).ravel()
        idx = sims.argsort()[::-1][:k]
        return [(chunks[i], float(sims[i])) for i in idx]
    except Exception:
        q = set(query.lower().split())
        scored = [(c, len(set(c.lower().split()) & q)) for c in chunks]
        return sorted(scored, key=lambda x:x[1], reverse=True)[:k]

def render():
    page_title("RAG Demo Studio", "No-API simulator: upload documents, chunk them, retrieve context with local TF-IDF, and generate a grounded answer trace.")
    docs = read_synthetic_documents()
    source = st.radio("Document source", ['Use synthetic industrial documents','Upload file'])
    text = ''
    if source.startswith('Use'):
        chosen = st.multiselect("Choose synthetic documents", list(docs.keys()), default=list(docs.keys())[:2])
        text = '\n\n'.join(docs[k] for k in chosen)
    else:
        uploaded = st.file_uploader("Upload PDF/TXT/CSV", type=['pdf','txt','csv'])
        text = read_uploaded(uploaded)
    mode = st.selectbox("Chunking strategy", ['Fixed-size','Paragraph-based'])
    size = st.slider("Chunk size", 250, 1200, 700, 50)
    chunks = chunk_text(text, mode, size)
    st.metric("Chunks created", len(chunks))
    with st.expander("Chunk preview"):
        for i,c in enumerate(chunks[:8], start=1): st.write(f"**Chunk {i}:** {c[:500]}")
    query = st.text_input("Ask a question", value="What are likely causes and actions for a quality anomaly?")
    top = retrieve(chunks, query, k=3)
    if top:
        st.subheader("Top Retrieved Chunks")
        for i,(chunk,score) in enumerate(top, start=1):
            st.markdown(f"**Rank {i} | Similarity: {score:.3f}**")
            st.write(chunk)
        answer = "Based on the retrieved context, the likely response is: " + " ".join([x[0].split('.')[0] for x in top]) + ". A human reviewer should validate this before operational use."
        st.subheader("Simulated Grounded Answer")
        st.success(answer)
        st.subheader("RAG Evaluation Checklist")
        for item in ['Faithfulness to retrieved chunks','Answer relevance','Context recall','Hallucination risk','Citation quality']:
            st.checkbox(item)
    footer()
