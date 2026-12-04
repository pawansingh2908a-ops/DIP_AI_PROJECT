import os

# Gemini API Configuration
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "AQ.Ab8RN6JhnUNiIlMaB6PEcMlsVdTrazNTnN_XK8l2KNfPDUU2uw")
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash-lite-tts")

# Flask Configuration
FLASK_HOST = "0.0.0.0"
FLASK_PORT = 5000
FLASK_DEBUG = False
SECRET_KEY = os.environ.get("SECRET_KEY", "dip-ai-secret-key-2024")

# Streamlit Configuration
STREAMLIT_PORT = 8501

# Project Phases
PROJECT_PHASES = [
    {
        "id": 1,
        "name": "Research & Planning",
        "duration": "2 weeks",
        "status": "completed",
        "tasks": [
            "Literature review on DIP techniques",
            "Define project scope and objectives",
            "Identify AI/ML frameworks",
            "Resource allocation planning",
        ],
    },
    {
        "id": 2,
        "name": "Data Collection & Preprocessing",
        "duration": "3 weeks",
        "status": "in_progress",
        "tasks": [
            "Gather image datasets",
            "Data augmentation pipeline",
            "Noise reduction preprocessing",
            "Dataset annotation and labeling",
        ],
    },
    {
        "id": 3,
        "name": "Model Architecture Design",
        "duration": "2 weeks",
        "status": "pending",
        "tasks": [
            "CNN architecture selection",
            "Transfer learning strategy",
            "Loss function design",
            "Hyperparameter tuning plan",
        ],
    },
    {
        "id": 4,
        "name": "Implementation",
        "duration": "4 weeks",
        "status": "pending",
        "tasks": [
            "Core DIP algorithm implementation",
            "AI model training pipeline",
            "API endpoint development",
            "UI/UX development",
        ],
    },
    {
        "id": 5,
        "name": "Testing & Validation",
        "duration": "2 weeks",
        "status": "pending",
        "tasks": [
            "Unit testing",
            "Integration testing",
            "Performance benchmarking",
            "User acceptance testing",
        ],
    },
    {
        "id": 6,
        "name": "Deployment & Documentation",
        "duration": "1 week",
        "status": "pending",
        "tasks": [
            "Cloud deployment setup",
            "API documentation",
            "User manual creation",
            "Project handover",
        ],
    },
]

TECH_STACK = {
    "AI/ML": ["TensorFlow", "PyTorch", "Scikit-learn", "OpenCV"],
    "Backend": ["Python", "Flask", "FastAPI", "PostgreSQL"],
    "Frontend": ["Streamlit", "React", "Tailwind CSS"],
    "DevOps": ["Docker", "GitHub Actions", "AWS/GCP"],
    "APIs": ["Google Gemini API", "REST APIs"],
}
