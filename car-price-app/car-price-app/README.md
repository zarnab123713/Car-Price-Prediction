# CarWorth · Lab 07: From Trained Model to Real Use

Run (from this folder):
    pip install -r requirements.txt
    python train.py                  # trains once -> saved-model/
    uvicorn api.main:app --reload    # API + website
    open http://127.0.0.1:8000       # UI;  API docs: /docs
    python -m pytest -q tests        # tests

Flow: train.py (pipeline + joblib) -> api/ (GET /options, GET /health, POST /predict) -> ui/ (index.html, styles.css, app.js)
