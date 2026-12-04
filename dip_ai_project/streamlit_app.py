import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from google import genai
import sys
import os

# ─── Page Config ───────────────────────────────────────────────────────────
st.set_page_config(
    page_title="DIP-AI Project Dashboard",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Config ─────────────────────────────────────────────────────────────────
sys.path.insert(0, os.path.dirname(__file__))
try:
    from config import GEMINI_API_KEY, GEMINI_MODEL, PROJECT_PHASES, TECH_STACK
except ImportError:
    GEMINI_API_KEY = "AQ.Ab8RN6JhnUNiIlMaB6PEcMlsVdTrazNTnN_XK8l2KNfPDUU2uw"
    GEMINI_MODEL = "gemini-3.8-flash-lite-tts"
    PROJECT_PHASES = []
    TECH_STACK = {}

FLASK_BASE_URL = "http://localhost:5000"

# Configure Gemini
_gemini_client = genai.Client(api_key=GEMINI_API_KEY)

# ─── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
  [data-testid="stSidebar"] { background: #1a1d2e; }
  .metric-card {
    background: #1a1d2e;
    border: 1px solid #2e3155;
    border-radius: 12px;
    padding: 20px;
    text-align: center;
  }
  .stButton > button {
    background: #6c63ff;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
  }
  .stButton > button:hover { background: #5a52e0; }
  .phase-box {
    background: #242740;
    border: 1px solid #2e3155;
    border-radius: 10px;
    padding: 16px;
    margin-bottom: 10px;
  }
  .stTextInput > div > input, .stTextArea > div > textarea {
    background: #1a1d2e;
    color: #e2e8f0;
    border: 1px solid #2e3155;
    border-radius: 8px;
  }
  h1, h2, h3 { color: #e2e8f0 !important; }
</style>
""", unsafe_allow_html=True)

# ─── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🔬 DIP-AI Project")
    st.markdown("**Build Plan Dashboard**")
    st.divider()

    page = st.radio(
        "Navigate",
        ["📊 Dashboard", "🗂️ Project Phases", "⚙️ Tech Stack", "🤖 AI Assistant", "📈 Analytics"],
        label_visibility="collapsed",
    )

    st.divider()
    st.markdown(f"**Model:** `{GEMINI_MODEL}`")
    st.markdown("**Status:** 🟢 Online")
    st.divider()
    st.markdown(
        "[🌐 Open Flask UI](http://localhost:5000)",
        unsafe_allow_html=True,
    )

# ─── Helper: Fetch from Flask API ───────────────────────────────────────────
def fetch_stats():
    try:
        r = requests.get(f"{FLASK_BASE_URL}/api/stats", timeout=3)
        return r.json() if r.ok else None
    except Exception:
        return None

def ask_gemini(prompt: str) -> str:
    try:
        system = (
            "You are a DIP-AI project expert. Answer questions about digital image processing, "
            "AI/ML, and project planning. Be concise and technical."
        )
        resp = _gemini_client.models.generate_content(
            model=GEMINI_MODEL,
            contents=f"{system}\n\nUser: {prompt}\nAssistant:",
        )
        return resp.text
    except Exception as e:
        return f"Error: {str(e)}"

# ─── Page: Dashboard ─────────────────────────────────────────────────────────
if page == "📊 Dashboard":
    st.title("📊 DIP-AI Project Build Plan")
    st.markdown("**Digital Image Processing + AI** — Comprehensive project dashboard")
    st.divider()

    stats = fetch_stats()

    # Metric cards
    col1, col2, col3, col4 = st.columns(4)
    total  = stats["total_phases"]   if stats else len(PROJECT_PHASES)
    done   = stats["completed"]      if stats else sum(1 for p in PROJECT_PHASES if p["status"] == "completed")
    active = stats["in_progress"]    if stats else sum(1 for p in PROJECT_PHASES if p["status"] == "in_progress")
    pend   = stats["pending"]        if stats else sum(1 for p in PROJECT_PHASES if p["status"] == "pending")
    pct    = stats["completion_percent"] if stats else round(done / total * 100, 1)

    with col1:
        st.metric("🎯 Total Phases", total)
    with col2:
        st.metric("✅ Completed", done)
    with col3:
        st.metric("⚡ In Progress", active)
    with col4:
        st.metric("⏳ Pending", pend)

    st.divider()

    # Progress
    st.subheader("Overall Progress")
    st.progress(done / total if total > 0 else 0)
    st.caption(f"{pct}% complete — {done} of {total} phases done")

    st.divider()

    # Donut chart
    col_a, col_b = st.columns([1, 1])

    with col_a:
        st.subheader("Phase Status Distribution")
        fig_pie = go.Figure(data=[go.Pie(
            labels=["Completed", "In Progress", "Pending"],
            values=[done, active, pend],
            hole=0.5,
            marker_colors=["#22c55e", "#f59e0b", "#6b7280"],
        )])
        fig_pie.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#e2e8f0"),
            showlegend=True,
            margin=dict(t=10, b=10),
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with col_b:
        st.subheader("Timeline (Weeks)")
        phase_names = [f"Ph {p['id']}: {p['name'][:18]}…" if len(p['name']) > 18 else f"Ph {p['id']}: {p['name']}"
                       for p in PROJECT_PHASES]
        durations = [int(p["duration"].split()[0]) for p in PROJECT_PHASES]
        colors_map = {"completed": "#22c55e", "in_progress": "#f59e0b", "pending": "#6b7280"}
        bar_colors = [colors_map.get(p["status"], "#6b7280") for p in PROJECT_PHASES]

        fig_bar = go.Figure(go.Bar(
            x=durations,
            y=phase_names,
            orientation="h",
            marker_color=bar_colors,
            text=[f"{d}w" for d in durations],
            textposition="auto",
        ))
        fig_bar.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#e2e8f0"),
            xaxis=dict(title="Weeks", color="#8892b0", gridcolor="#2e3155"),
            yaxis=dict(color="#8892b0"),
            margin=dict(t=10, b=10, l=10),
        )
        st.plotly_chart(fig_bar, use_container_width=True)


# ─── Page: Project Phases ────────────────────────────────────────────────────
elif page == "🗂️ Project Phases":
    st.title("🗂️ Project Phases")
    st.markdown("Detailed breakdown of all DIP-AI project phases and tasks.")
    st.divider()

    status_filter = st.selectbox("Filter by Status", ["All", "completed", "in_progress", "pending"])

    for phase in PROJECT_PHASES:
        if status_filter != "All" and phase["status"] != status_filter:
            continue

        icon = {"completed": "✅", "in_progress": "⚡", "pending": "⏳"}.get(phase["status"], "⏳")
        label = {"completed": "Completed", "in_progress": "In Progress", "pending": "Pending"}.get(phase["status"])

        with st.expander(f"{icon} Phase {phase['id']}: {phase['name']} — {label} ({phase['duration']})", expanded=(phase["status"] == "in_progress")):
            col1, col2 = st.columns([2, 1])

            with col1:
                st.markdown("**Tasks:**")
                for task in phase["tasks"]:
                    check = "✅" if phase["status"] == "completed" else "○"
                    st.markdown(f"&nbsp;&nbsp;{check} {task}")

            with col2:
                st.markdown(f"**Duration:** {phase['duration']}")
                st.markdown(f"**Status:** {label}")
                st.markdown(f"**Tasks:** {len(phase['tasks'])}")

                if st.button(f"🤖 Ask AI about Phase {phase['id']}", key=f"ask_{phase['id']}"):
                    with st.spinner("Thinking..."):
                        answer = ask_gemini(f"Explain Phase {phase['id']}: {phase['name']} in a DIP-AI project. What are the key activities and deliverables?")
                    st.info(answer)


# ─── Page: Tech Stack ────────────────────────────────────────────────────────
elif page == "⚙️ Tech Stack":
    st.title("⚙️ Technology Stack")
    st.markdown("All technologies powering the DIP-AI project.")
    st.divider()

    icons = {"AI/ML": "🧠", "Backend": "⚙️", "Frontend": "🖥️", "DevOps": "🚀", "APIs": "🔌"}
    cols = st.columns(len(TECH_STACK))

    for i, (category, techs) in enumerate(TECH_STACK.items()):
        with cols[i]:
            st.markdown(f"### {icons.get(category, '🔧')} {category}")
            for tech in techs:
                st.markdown(f"▸ **{tech}**")
            if st.button(f"Learn {category}", key=f"learn_{category}"):
                with st.spinner(f"Loading {category} details..."):
                    answer = ask_gemini(f"Briefly explain the role of {', '.join(techs)} in the {category} layer of a DIP-AI project.")
                st.info(answer)

    st.divider()
    st.subheader("📊 Tech Distribution")
    df = pd.DataFrame([
        {"Category": cat, "Count": len(techs)}
        for cat, techs in TECH_STACK.items()
    ])
    fig = px.bar(
        df, x="Category", y="Count", color="Category",
        color_discrete_sequence=px.colors.qualitative.Plotly,
        template="plotly_dark",
    )
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", showlegend=False)
    st.plotly_chart(fig, use_container_width=True)


# ─── Page: AI Assistant ──────────────────────────────────────────────────────
elif page == "🤖 AI Assistant":
    st.title("🤖 DIP-AI Assistant")
    st.markdown(f"Powered by **{GEMINI_MODEL}** · Google Gemini API")
    st.divider()

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Quick prompts
    st.subheader("💡 Quick Prompts")
    prompts = [
        "What is Digital Image Processing?",
        "Best CNN architecture for image segmentation?",
        "How to reduce noise in medical images?",
        "Explain transfer learning for DIP tasks",
        "Create a 3-month DIP-AI project roadmap",
    ]
    cols = st.columns(len(prompts))
    for i, p in enumerate(prompts):
        with cols[i]:
            if st.button(p[:25] + "…" if len(p) > 25 else p, key=f"prompt_{i}"):
                st.session_state.pending_prompt = p

    st.divider()

    # Chat history
    for msg in st.session_state.chat_history:
        role = msg["role"]
        with st.chat_message(role):
            st.markdown(msg["content"])

    # Input
    user_input = st.chat_input("Ask about DIP-AI project...")

    # Handle quick prompt
    if hasattr(st.session_state, "pending_prompt"):
        user_input = st.session_state.pending_prompt
        del st.session_state.pending_prompt

    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = ask_gemini(user_input)
            st.markdown(response)
            st.session_state.chat_history.append({"role": "assistant", "content": response})

    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()


# ─── Page: Analytics ────────────────────────────────────────────────────────
elif page == "📈 Analytics":
    st.title("📈 Project Analytics")
    st.divider()

    # Phase completion timeline (Gantt-style)
    st.subheader("Phase Timeline (Gantt Chart)")

    start_weeks = 0
    gantt_data = []
    for phase in PROJECT_PHASES:
        dur = int(phase["duration"].split()[0])
        gantt_data.append({
            "Phase": f"Ph{phase['id']}: {phase['name']}",
            "Start": start_weeks,
            "End": start_weeks + dur,
            "Duration": dur,
            "Status": phase["status"],
        })
        start_weeks += dur

    df_gantt = pd.DataFrame(gantt_data)
    color_map = {"completed": "#22c55e", "in_progress": "#f59e0b", "pending": "#6b7280"}

    fig_gantt = go.Figure()
    for _, row in df_gantt.iterrows():
        fig_gantt.add_trace(go.Bar(
            x=[row["Duration"]],
            y=[row["Phase"]],
            base=[row["Start"]],
            orientation="h",
            marker_color=color_map.get(row["Status"], "#6b7280"),
            name=row["Status"],
            showlegend=False,
            text=f"{row['Duration']}w",
            textposition="inside",
        ))

    fig_gantt.update_layout(
        barmode="stack",
        xaxis_title="Weeks from Project Start",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e2e8f0"),
        xaxis=dict(gridcolor="#2e3155"),
        yaxis=dict(gridcolor="#2e3155"),
        height=350,
    )
    st.plotly_chart(fig_gantt, use_container_width=True)

    st.divider()

    # Task count per phase
    st.subheader("Tasks per Phase")
    task_data = pd.DataFrame([
        {"Phase": f"Ph{p['id']}", "Tasks": len(p["tasks"]), "Status": p["status"]}
        for p in PROJECT_PHASES
    ])

    fig_tasks = px.bar(
        task_data, x="Phase", y="Tasks", color="Status",
        color_discrete_map={"completed": "#22c55e", "in_progress": "#f59e0b", "pending": "#6b7280"},
        template="plotly_dark",
    )
    fig_tasks.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_tasks, use_container_width=True)

    # Summary table
    st.subheader("Phase Summary Table")
    summary_df = pd.DataFrame([
        {
            "Phase": f"{p['id']}. {p['name']}",
            "Duration": p["duration"],
            "Tasks": len(p["tasks"]),
            "Status": p["status"].replace("_", " ").title(),
        }
        for p in PROJECT_PHASES
    ])
    st.dataframe(summary_df, use_container_width=True, hide_index=True)
