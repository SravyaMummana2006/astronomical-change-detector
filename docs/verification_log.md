# Astronomical Change Detector Verification Log

## 1. Clean Virtual Environment & `requirements.txt`

Commands run on `2026-11-26`:
```powershell
cd "C:\Users\Sravya mummana\astronomical-change-detector"
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --default-timeout=60 fastapi uvicorn pandas numpy pytest
.\.venv\Scripts\python.exe -m pip freeze | Out-File -Encoding utf8 requirements.txt
```

## 2. Unit Tests (`tests/test_change_engine.py`)

Command run on `2026-11-26`:
```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Output:
```text
============================= test session starts =============================
platform win32 -- Python 3.11.9, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\Sravya mummana\astronomical-change-detector\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\Sravya mummana\astronomical-change-detector
plugins: anyio-4.16.0
collecting ... collected 3 items

tests/test_change_engine.py::test_brightness_delta_and_percent_change PASSED [ 33%]
tests/test_change_engine.py::test_confidence_scoring_and_levels PASSED   [ 66%]
tests/test_change_engine.py::test_explanation_labels PASSED              [100%]

============================== 3 passed in 5.88s ==============================
```
