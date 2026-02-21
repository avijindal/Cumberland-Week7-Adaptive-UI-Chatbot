# Adaptive UI Chatbot (Week 7)

## Run (Windows)
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip

# Install CPU torch (recommended)
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt

python app.py

Open the Gradio UI shown in terminal output (usually http://127.0.0.1:7860).
