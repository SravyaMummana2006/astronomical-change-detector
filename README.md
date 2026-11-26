# Astronomical Change Detection Dashboard

A small rule-based prototype with a FastAPI backend and static Chart.js/Tailwind dashboard for flagging simulated stellar luminosity variations.

## What It Does

- **Backend API (`backend/main.py`):** Loads `backend/star_dataset.csv`, samples the first 20 rows, generates a simulated prior observation (`luminosity * random.uniform(0.8, 1.2)`), computes `abs(luminosity - simulated_previous)` and `confidence_score = brightness_change * 5`, and returns ranked results with rule-based labels (`High`, `Medium`, `Low`) at `GET /analyze`.
- **Change Engine (`backend/change_engine.py`):** Provides rule-based time-series helper functions (`compute_brightness_change`, `flag_significant_changes`, `compute_confidence`, `generate_explanation`) computing brightness delta, percent change, SNR-like confidence levels, and text labels.
- **Frontend (`frontend/index.html`):** Fetches `http://127.0.0.1:8000/analyze`, renders a Chart.js bar chart and ranked HTML table, and exports results to CSV.

> Note: This is a rule-based prototype, not a machine learning model or real multi-epoch sky-survey pipeline. `backend/main.py` simulates prior-night brightness randomly on single-epoch rows from `star_dataset.csv`.

## Installation

```bash
git clone https://github.com/SravyaMummana2006/astronomical-change-detector.git
cd astronomical-change-detector
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## How to Run

1. Start the FastAPI backend:
   ```bash
   cd backend
   uvicorn main:app --reload
   ```
2. Open `frontend/index.html` in your browser (or via VS Code Live Server) and click **Analyze Sky Data**.

## Tests

Unit tests cover `backend/change_engine.py` (delta, percent change, significance flag, confidence scoring/levels, and explanation labels):

```bash
pytest -v
```

Verified locally: **3 passed** (see [docs/verification_log.md](docs/verification_log.md)).

## Known Limitations

- **Simulated baseline:** `GET /analyze` generates a synthetic previous luminosity (`random.uniform(0.8, 1.2)`) on the first 20 rows of `star_dataset.csv` rather than reading multi-epoch telescope observations; `backend/main.py` does not currently wire into `change_engine.py`.
- **Fixed heuristic thresholds:** Confidence tiers (`> 50`, `> 20` in `main.py`; `> 5`, `> 2` in `change_engine.py`) and the `10%` change threshold are hand-set rules with no empirical precision/recall calibration.
- **CORS & static UI:** `main.py` enables wildcard CORS for local development; `frontend/index.html` loads Tailwind and Chart.js from CDNs.
