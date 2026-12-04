# DIP-AI Project Build Plan

A full-stack web application combining **Flask** + **Streamlit** + **Google Gemini AI** for managing and exploring a Digital Image Processing + AI project build plan.

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Start Flask backend
```bash
python app.py
```
Runs at: **http://localhost:5000**

### 3. Start Streamlit dashboard (new terminal)
```bash
streamlit run streamlit_app.py
```
Runs at: **http://localhost:8501**

### 4. Or use the PowerShell startup script
```powershell
.\start.ps1
```

---

## 📁 Project Structure

```
dip_ai_project/
├── app.py                  # Flask backend + REST API
├── streamlit_app.py        # Streamlit dashboard
├── config.py               # Configuration & project data
├── requirements.txt        # Python dependencies
├── start.ps1               # Startup script
├── templates/
│   ├── base.html           # Base layout (sidebar + topbar)
│   ├── index.html          # Dashboard page
│   ├── phases.html         # Project phases page
│   ├── tech_stack.html     # Tech stack page
│   └── ai_assistant.html   # AI chat page
└── static/
    ├── css/style.css       # Dark theme styles
    └── js/main.js          # UI interactions
```

---

## 🌐 Flask Pages

| Route | Description |
|-------|-------------|
| `/` | Main dashboard with stats & timeline |
| `/phases` | All project phases with task lists |
| `/tech-stack` | Technology stack overview |
| `/ai-assistant` | Gemini-powered chat interface |

## 🔌 REST API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/phases` | All project phases |
| GET | `/api/phases/<id>` | Single phase |
| PUT | `/api/phases/<id>/status` | Update phase status |
| GET | `/api/stats` | Project statistics |
| POST | `/api/chat` | Gemini AI chat |
| POST | `/api/generate-plan` | AI-generated project plan |

---

## 🤖 AI Features (Gemini API)

- **Chat assistant** on Flask UI and Streamlit
- **Phase explanations** — click "Ask AI" on any phase
- **Tech stack explanations** per category
- **Custom project plan generator** with topic & duration inputs

---

## 🛠️ Tech Stack Used

| Layer | Technologies |
|-------|-------------|
| Backend | Python, Flask, Flask-CORS |
| AI | Google Gemini API (`gemini-3.8-flash-lite-tts`) |
| Frontend (1) | Jinja2 templates, Vanilla JS, CSS |
| Frontend (2) | Streamlit, Plotly |
| Data | Pandas, NumPy |
| Images | Pillow, OpenCV |

---

## ⚙️ Configuration

Edit `config.py` to change:
- `GEMINI_API_KEY` — your Gemini API key
- `GEMINI_MODEL` — the Gemini model to use
- `PROJECT_PHASES` — add/edit project phases
- `TECH_STACK` — add/edit technologies
