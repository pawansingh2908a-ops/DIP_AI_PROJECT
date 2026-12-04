from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from google import genai
from google.genai import types
import json
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))
from config import GEMINI_API_KEY, GEMINI_MODEL, SECRET_KEY, FLASK_HOST, FLASK_PORT, FLASK_DEBUG, PROJECT_PHASES, TECH_STACK

app = Flask(__name__)
app.secret_key = SECRET_KEY
CORS(app)

# Configure Gemini API
_gemini_client = genai.Client(api_key=GEMINI_API_KEY)

def ask_gemini(prompt: str) -> str:
    """Call Gemini and return the response text."""
    response = _gemini_client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
    )
    return response.text


# ─── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Main dashboard page."""
    return render_template(
        "index.html",
        phases=PROJECT_PHASES,
        tech_stack=TECH_STACK,
        total_phases=len(PROJECT_PHASES),
        completed=sum(1 for p in PROJECT_PHASES if p["status"] == "completed"),
        in_progress=sum(1 for p in PROJECT_PHASES if p["status"] == "in_progress"),
        pending=sum(1 for p in PROJECT_PHASES if p["status"] == "pending"),
    )


@app.route("/phases")
def phases():
    """Project phases detail page."""
    return render_template("phases.html", phases=PROJECT_PHASES)


@app.route("/tech-stack")
def tech_stack_page():
    """Technology stack overview page."""
    return render_template("tech_stack.html", tech_stack=TECH_STACK)


@app.route("/ai-assistant")
def ai_assistant():
    """AI assistant powered by Gemini."""
    return render_template("ai_assistant.html", model_name=GEMINI_MODEL)


# ─── API Endpoints ─────────────────────────────────────────────────────────────

@app.route("/api/chat", methods=["POST"])
def chat():
    """Gemini-powered AI chat endpoint."""
    data = request.get_json()
    if not data or "message" not in data:
        return jsonify({"error": "No message provided"}), 400

    user_message = data["message"].strip()
    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    try:
        system_prompt = (
            "You are an expert AI assistant for the DIP-AI (Digital Image Processing + AI) project. "
            "You help with project planning, digital image processing concepts, AI/ML architectures, "
            "build strategies, and technical guidance. Be concise, technical, and helpful."
        )
        full_prompt = f"{system_prompt}\n\nUser: {user_message}\nAssistant:"
        reply = ask_gemini(full_prompt)
        return jsonify({"reply": reply, "model": GEMINI_MODEL})

    except Exception as e:
        return jsonify({"error": f"AI error: {str(e)}"}), 500


@app.route("/api/phases", methods=["GET"])
def get_phases():
    """Return all project phases as JSON."""
    return jsonify(PROJECT_PHASES)


@app.route("/api/phases/<int:phase_id>", methods=["GET"])
def get_phase(phase_id):
    """Return a specific phase by ID."""
    phase = next((p for p in PROJECT_PHASES if p["id"] == phase_id), None)
    if phase is None:
        return jsonify({"error": "Phase not found"}), 404
    return jsonify(phase)


@app.route("/api/phases/<int:phase_id>/status", methods=["PUT"])
def update_phase_status(phase_id):
    """Update the status of a project phase."""
    data = request.get_json()
    if not data or "status" not in data:
        return jsonify({"error": "No status provided"}), 400

    valid_statuses = ["pending", "in_progress", "completed"]
    new_status = data["status"]
    if new_status not in valid_statuses:
        return jsonify({"error": f"Invalid status. Choose from: {valid_statuses}"}), 400

    phase = next((p for p in PROJECT_PHASES if p["id"] == phase_id), None)
    if phase is None:
        return jsonify({"error": "Phase not found"}), 404

    phase["status"] = new_status
    return jsonify({"message": "Status updated", "phase": phase})


@app.route("/api/stats", methods=["GET"])
def get_stats():
    """Return project statistics."""
    stats = {
        "total_phases": len(PROJECT_PHASES),
        "completed": sum(1 for p in PROJECT_PHASES if p["status"] == "completed"),
        "in_progress": sum(1 for p in PROJECT_PHASES if p["status"] == "in_progress"),
        "pending": sum(1 for p in PROJECT_PHASES if p["status"] == "pending"),
        "tech_categories": len(TECH_STACK),
        "total_technologies": sum(len(v) for v in TECH_STACK.values()),
    }
    stats["completion_percent"] = round(
        (stats["completed"] / stats["total_phases"]) * 100, 1
    )
    return jsonify(stats)


@app.route("/api/generate-plan", methods=["POST"])
def generate_plan():
    """Generate a custom project plan using Gemini AI."""
    data = request.get_json()
    topic = data.get("topic", "digital image processing with AI")
    duration = data.get("duration", "3 months")

    try:
        prompt = (
            f"Create a detailed project build plan for: {topic}\n"
            f"Timeline: {duration}\n"
            "Include: phases, milestones, tech stack recommendations, risks, and deliverables. "
            "Format as a structured plan with clear sections."
        )
        plan = ask_gemini(prompt)
        return jsonify({"plan": plan, "topic": topic, "duration": duration})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ─── Entry Point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 60)
    print("  DIP-AI Project Build Plan — Flask Backend")
    print(f"  Running at: http://{FLASK_HOST}:{FLASK_PORT}")
    print(f"  Gemini Model: {GEMINI_MODEL}")
    print("=" * 60)
    app.run(host=FLASK_HOST, port=FLASK_PORT, debug=FLASK_DEBUG)
