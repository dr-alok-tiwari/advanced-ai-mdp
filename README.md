# Advanced AI MDP Streamlit Studio

A local, no-paid-API Streamlit learning and delivery studio for the **Advanced Artificial Intelligence Management Development Programme** by Goa Institute of Management.

Created by: **Dr Alok Tiwari**  
Programme Director: **Dr Alok Tiwari**

## What is included

- Role-based local login
- Programme overview and architecture comparison
- 8-module explorer
- 60-session planner
- Participant learning dashboard
- 10 hands-on lab worksheets
- No-API RAG simulator using local TF-IDF retrieval
- No-API agentic AI workflow simulator
- Fine-tuning and alignment planner
- Production AI readiness simulator
- Governance studio with model card and risk report generation
- Capstone studio
- Quiz engine with 15 questions per module
- Feedback dashboards
- Certificate generator
- Admin panel

## Sample login credentials

| Role | Username | Password |
|---|---|---|
| Programme Director | director | gim@director |
| Faculty | faculty | gim@faculty |
| MDP Office | mdp | gim@office |
| Participant | participant | gim@learn |

## Installation: macOS/Linux

```bash
cd advanced_ai_mdp_streamlit_studio
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

## Installation: Windows PowerShell

```powershell
cd advanced_ai_mdp_streamlit_studio
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

## Push to GitHub

```bash
git init
git add .
git commit -m "Initial Advanced AI MDP Streamlit Studio"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

## Deploy to Streamlit Community Cloud

1. Push this folder to a public or private GitHub repository.
2. Go to Streamlit Community Cloud.
3. Create a new app.
4. Select your repository, branch `main`, and file `app.py`.
5. Add no secrets; the app does not require paid APIs.
6. Deploy.

## Notes

- The RAG and agentic AI sections are **simulation-first** and do not call OpenAI or paid APIs.
- Replace `assets/tata_steel_placeholder.png` with the official logo only if usage is permitted.
- Replace synthetic documents with sanitised internal documents only after client approval.
- Local CSV/JSON files can be replaced with real cohort data.
