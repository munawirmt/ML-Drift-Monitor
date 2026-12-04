# Model Drift & Data Quality Monitor

A lightweight ML observability service built with Python, `pandas`, `scipy` (KS-test), `FastAPI`, and `pytest`. It inspects incoming inference batches against a reference dataset to catch missing values (`QUALITY_ALERT`) and statistical feature shifts (`DRIFT_ALERT`).

# Model Drift & Data Quality Monitor (ML Observability Tool)

പ്രൊഡക്ഷനിൽ റൺ ചെയ്യുന്ന ഒരു ML മോഡലിലേക്ക് വരുന്ന പുതിയ ഡാറ്റ (incoming traffic) പഴയ ട്രെയിനിംഗ് ഡാറ്റയിൽ നിന്ന് എത്രത്തോളം മാറിപ്പോയി (Data Drift) എന്ന് കണ്ടുപിടിക്കുന്ന ടൂൾ.

## Project Structure

```text
ml-drift-monitor/
├── data/
│   ├── reference.json    # Baseline reference distribution
│   └── batches.json      # Evaluation batches (healthy, drifted, missing-value)
├── src/
│   ├── __init__.py
│   ├── monitor.py        # Data quality & KS-test / mean-shift drift logic
│   ├── evaluate.py       # Offline evaluation runner tracking pass rate and latency
│   └── app.py            # FastAPI REST service exposing /health and /monitor
├── tests/
│   └── test_monitor.py   # Unit and API endpoint tests using pytest
└── README.md
```

## Setup & Usage

1. Install dependencies:
   ```bash
   pip install pandas scipy fastapi uvicorn pytest httpx
   ```

2. Run offline evaluation:
   ```bash
   cd src
   python evaluate.py
   ```

3. Run unit and API tests:
   ```bash
   pytest
   ```

4. Start the FastAPI server:
   ```bash
   python -m uvicorn src.app:app --reload
   ```