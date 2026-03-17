import subprocess
import os
import sys
import time


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

backend_dir = os.path.join(BASE_DIR, "backend")
frontend_dir = os.path.join(BASE_DIR, "frontend")

backend_python = os.path.join(backend_dir, "venv", "Scripts", "python.exe")
frontend_python = os.path.join(frontend_dir, "venv", "Scripts", "python.exe")

print("🚀 Starting Ollama...")

ollama = subprocess.Popen(
    ["ollama", "serve"],
)

time.sleep(2)

print("🚀 Starting FastAPI backend...")

backend = subprocess.Popen(
    [
        backend_python,
        "-m",
        "uvicorn",
        "app.main:app",
        "--reload"
    ],
    cwd=backend_dir
)

time.sleep(2)

print("🚀 Starting Streamlit frontend...")

frontend = subprocess.Popen(
    [
        frontend_python,
        "-m",
        "streamlit",
        "run",
        "app.py"
    ],
    cwd=frontend_dir
)

print("\n✅ System Started")
print("Backend:  http://127.0.0.1:8000")
print("Frontend: http://localhost:8501\n")

backend.wait()
frontend.wait()
ollama.wait()