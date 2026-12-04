from fastapi.testclient import TestClient
from src.monitor import monitor_batch
from src.app import app

client = TestClient(app)

SAMPLE_REF = [
    {"amount": 120.0, "credit_score": 710},
    {"amount": 150.0, "credit_score": 725},
    {"amount": 95.0, "credit_score": 690},
    {"amount": 200.0, "credit_score": 740},
    {"amount": 180.0, "credit_score": 715},
]


def test_healthy_batch():
    batch = [
        {"amount": 130.0, "credit_score": 712},
        {"amount": 160.0, "credit_score": 722},
        {"amount": 110.0, "credit_score": 695},
    ]
    res = monitor_batch(SAMPLE_REF, batch)
    assert res["status"] == "HEALTHY"
    assert res["drifted_features"] == []


def test_drift_alert():
    batch = [
        {"amount": 5000.0, "credit_score": 480},
        {"amount": 5200.0, "credit_score": 490},
        {"amount": 4900.0, "credit_score": 470},
    ]
    res = monitor_batch(SAMPLE_REF, batch)
    assert res["status"] == "DRIFT_ALERT"
    assert "amount" in res["drifted_features"]


def test_quality_alert_on_nulls():
    batch = [
        {"amount": 140.0, "credit_score": None},
        {"amount": 150.0, "credit_score": 710},
    ]
    res = monitor_batch(SAMPLE_REF, batch)
    assert res["status"] == "QUALITY_ALERT"
    assert len(res["quality_issues"]) == 1


def test_monitor_api_endpoint():
    response = client.post(
        "/monitor",
        json={
            "records": [
                {"amount": 5500.0, "credit_score": 485},
                {"amount": 5800.0, "credit_score": 495},
            ]
        },
    )
    assert response.status_code == 200
    assert response.json()["status"] == "DRIFT_ALERT"