# Changes Summary (`polish/pre-application`)

## What Changed
- Populated `requirements.txt` via `pip freeze` inside a clean Python 3.11 virtual environment containing only the required packages (`fastapi`, `uvicorn`, `pandas`, `numpy`, `pytest`, and their transitive dependencies).
- Added `.gitignore` (ignoring `.venv/`, `__pycache__/`, `.pytest_cache/`, `.env`).
- Added `tests/test_change_engine.py` with 3 tests covering `compute_brightness_change` (delta and percent change), `flag_significant_changes`, `compute_confidence` (score and `High`/`Medium`/`Low` levels), and `generate_explanation` labels.
- Rewrote `README.md` to honestly describe the project as a small rule-based prototype (noting that `backend/main.py` simulates prior-night brightness randomly rather than comparing real multi-epoch survey data) and added `Known Limitations`.
- Added `docs/verification_log.md`.

## Verified Metrics & Commands
- `.\.venv\Scripts\python.exe -m pytest -v`: **3 passed** in 5.88s.

## Remaining Limitations / Unverified Items
- `uvicorn` HTTP endpoint (`GET /analyze`) and `frontend/index.html` were not launched in a live browser in this session.
- `backend/main.py` simulates variation using `random.uniform(0.8, 1.2)` rather than invoking `change_engine.py` on real multi-epoch observations.
