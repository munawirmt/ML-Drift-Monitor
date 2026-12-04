import json
import logging
from pathlib import Path
from typing import Any
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.monitor import monitor_batch

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger("drift_monitor")

app = FastAPI(title="Model Drift & Data Quality Monitor API", version="1.0.0")

REF_PATH = Path(__file__).resolve().parent.parent / "data" / "reference.json"


class MonitorRequest(BaseModel):
    records: list[dict[str, Any]] = Field(
        ...,
        examples=[
            [
                {"amount": 135.0, "credit_score": 712},
                {"amount": 165.0, "credit_score": 728},
            ]
        ],
    )


def _load_reference() -> list[dict[str, Any]]:
    if not REF_PATH.exists():
        raise HTTPException(status_code=500, detail="reference.json not found")
    with REF_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "service": "Model Drift & Data Quality Monitor API",
        "docs": "/docs",
        "health": "/health",
        "monitor_endpoint": "/monitor",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/monitor")
def monitor_endpoint(payload: MonitorRequest) -> dict[str, Any]:
    ref_records = _load_reference()
    result = monitor_batch(ref_records, payload.records)
    logger.info(
        "status=%s | drifted_features=%s | quality_issues=%s",
        result["status"],
        result["drifted_features"],
        len(result["quality_issues"]),
    )
    return result