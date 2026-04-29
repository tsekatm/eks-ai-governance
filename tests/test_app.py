"""Tests for app/main.py — written before implementation (TDD)."""
import pytest
from fastapi.testclient import TestClient

from app.main import app, audit_log

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_audit_log():
    audit_log.clear()
    yield
    audit_log.clear()


class TestHealthEndpoints:
    def test_healthz_returns_200(self):
        response = client.get("/healthz")
        assert response.status_code == 200

    def test_healthz_status_ok(self):
        response = client.get("/healthz")
        assert response.json()["status"] == "ok"

    def test_ready_returns_200(self):
        response = client.get("/ready")
        assert response.status_code == 200

    def test_ready_status_ready(self):
        response = client.get("/ready")
        assert response.json()["status"] == "ready"


class TestPredictEndpoint:
    VALID_PAYLOAD = {
        "customer_id": "cust-001",
        "tenure_months": 24.0,
        "monthly_charges": 65.0,
        "total_charges": 1560.0,
        "num_complaints": 0,
    }

    def test_predict_returns_200(self):
        response = client.post("/predict", json=self.VALID_PAYLOAD)
        assert response.status_code == 200

    def test_predict_response_contains_customer_id(self):
        response = client.post("/predict", json=self.VALID_PAYLOAD)
        assert response.json()["customer_id"] == "cust-001"

    def test_predict_response_contains_churn_probability(self):
        response = client.post("/predict", json=self.VALID_PAYLOAD)
        data = response.json()
        assert "churn_probability" in data
        assert 0.0 <= data["churn_probability"] <= 1.0

    def test_predict_response_prediction_is_churn_or_retain(self):
        response = client.post("/predict", json=self.VALID_PAYLOAD)
        assert response.json()["prediction"] in ("churn", "retain")

    def test_predict_response_contains_model_version(self):
        response = client.post("/predict", json=self.VALID_PAYLOAD)
        assert "model_version" in response.json()

    def test_predict_response_contains_request_id(self):
        response = client.post("/predict", json=self.VALID_PAYLOAD)
        assert "request_id" in response.json()

    def test_predict_missing_field_returns_422(self):
        payload = {k: v for k, v in self.VALID_PAYLOAD.items() if k != "monthly_charges"}
        response = client.post("/predict", json=payload)
        assert response.status_code == 422

    def test_high_risk_customer_predicts_churn(self):
        payload = {
            "customer_id": "cust-high-risk",
            "tenure_months": 1.0,
            "monthly_charges": 120.0,
            "total_charges": 120.0,
            "num_complaints": 5,
        }
        response = client.post("/predict", json=payload)
        assert response.json()["prediction"] == "churn"

    def test_low_risk_customer_predicts_retain(self):
        payload = {
            "customer_id": "cust-low-risk",
            "tenure_months": 60.0,
            "monthly_charges": 40.0,
            "total_charges": 2400.0,
            "num_complaints": 0,
        }
        response = client.post("/predict", json=payload)
        assert response.json()["prediction"] == "retain"


class TestAuditLog:
    VALID_PAYLOAD = {
        "customer_id": "cust-audit",
        "tenure_months": 12.0,
        "monthly_charges": 55.0,
        "total_charges": 660.0,
        "num_complaints": 1,
    }

    def test_audit_log_empty_initially(self):
        response = client.get("/governance/audit-log")
        assert response.status_code == 200
        assert response.json()["entries"] == []

    def test_audit_log_records_prediction(self):
        client.post("/predict", json=self.VALID_PAYLOAD)
        response = client.get("/governance/audit-log")
        assert len(response.json()["entries"]) == 1

    def test_audit_log_entry_contains_customer_id(self):
        client.post("/predict", json=self.VALID_PAYLOAD)
        entry = client.get("/governance/audit-log").json()["entries"][0]
        assert entry["customer_id"] == "cust-audit"

    def test_audit_log_entry_contains_prediction(self):
        client.post("/predict", json=self.VALID_PAYLOAD)
        entry = client.get("/governance/audit-log").json()["entries"][0]
        assert "prediction" in entry

    def test_audit_log_total_count(self):
        client.post("/predict", json=self.VALID_PAYLOAD)
        client.post("/predict", json={**self.VALID_PAYLOAD, "customer_id": "cust-b"})
        assert client.get("/governance/audit-log").json()["total"] == 2


class TestModelCard:
    def test_model_card_returns_200(self):
        response = client.get("/governance/model-card")
        assert response.status_code == 200

    def test_model_card_contains_version(self):
        assert "version" in client.get("/governance/model-card").json()

    def test_model_card_contains_metrics(self):
        card = client.get("/governance/model-card").json()
        assert "metrics" in card
        assert "accuracy" in card["metrics"]

    def test_model_card_contains_fairness(self):
        card = client.get("/governance/model-card").json()
        assert "fairness" in card

    def test_model_card_contains_governance_tier(self):
        card = client.get("/governance/model-card").json()
        assert "governance_tier" in card
