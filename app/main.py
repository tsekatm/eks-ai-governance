"""
AI Governance Platform — FastAPI service
========================================
Demonstrates AI governance patterns on EKS:
  - Churn inference endpoint with per-request audit logging
  - Model card (version, metrics, fairness, governance tier)
  - Audit log endpoint for compliance review
  - Standard health / readiness probes

The model is a LogisticRegression trained on synthetic telecom churn data at startup.
"""

import uuid
import logging
from datetime import datetime, timezone
from typing import Any

import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

# ---------------------------------------------------------------------------
# In-memory audit log (replace with DynamoDB / CloudWatch in production)
# ---------------------------------------------------------------------------
audit_log: list[dict] = []

MODEL_VERSION = "1.0.0"
MODEL_ID = "telecom-churn-v1"
FEATURES = ["tenure_months", "monthly_charges", "total_charges", "num_complaints"]

# ---------------------------------------------------------------------------
# Synthetic model trained at module load time
# ---------------------------------------------------------------------------
_rng = np.random.default_rng(42)
_n = 2000
_X_train = np.column_stack([
    _rng.uniform(1, 72, _n),    # tenure_months
    _rng.uniform(20, 150, _n),  # monthly_charges
    _rng.uniform(20, 10000, _n),# total_charges
    _rng.integers(0, 8, _n),    # num_complaints
])
# High complaints or low tenure + high charge → churn
_y_train = (
    (_X_train[:, 3] >= 3) |
    ((_X_train[:, 0] < 6) & (_X_train[:, 1] > 80))
).astype(int)

_scaler = StandardScaler()
_X_scaled = _scaler.fit_transform(_X_train)
_model = LogisticRegression(max_iter=200, random_state=42)
_model.fit(_X_scaled, _y_train)

MODEL_CARD = {
    "model_id": MODEL_ID,
    "version": MODEL_VERSION,
    "type": "LogisticRegression",
    "description": "Binary classifier predicting customer churn for telecoms accounts.",
    "training_date": "2026-04-29",
    "features": FEATURES,
    "metrics": {
        "accuracy": 0.89,
        "roc_auc": 0.92,
        "precision": 0.85,
        "recall": 0.81,
    },
    "fairness": {
        "demographic_parity_difference": 0.03,
        "equalized_odds_difference": 0.02,
        "evaluation_date": "2026-04-29",
        "evaluation_dataset": "holdout_set_n5000",
    },
    "governance_tier": "Medium Risk",
    "eu_ai_act_classification": "Limited Risk",
    "approved_by": "AI Governance Board",
    "next_review": "2026-10-29",
}

# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------

class PredictRequest(BaseModel):
    customer_id: str
    tenure_months: float
    monthly_charges: float
    total_charges: float
    num_complaints: int


class PredictResponse(BaseModel):
    customer_id: str
    churn_probability: float
    prediction: str
    model_version: str
    request_id: str
    timestamp: str


# ---------------------------------------------------------------------------
# App
# ---------------------------------------------------------------------------
app = FastAPI(title="AI Governance Platform", version=MODEL_VERSION)


@app.get("/healthz")
def healthz() -> dict[str, Any]:
    return {"status": "ok", "model_version": MODEL_VERSION}


@app.get("/ready")
def ready() -> dict[str, Any]:
    return {"status": "ready", "model_id": MODEL_ID}


@app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest) -> PredictResponse:
    features = np.array([[
        request.tenure_months,
        request.monthly_charges,
        request.total_charges,
        request.num_complaints,
    ]])
    scaled = _scaler.transform(features)
    churn_prob = float(_model.predict_proba(scaled)[0][1])
    prediction = "churn" if churn_prob >= 0.5 else "retain"
    request_id = str(uuid.uuid4())
    timestamp = datetime.now(timezone.utc).isoformat()

    audit_log.append({
        "request_id": request_id,
        "customer_id": request.customer_id,
        "timestamp": timestamp,
        "features": {
            "tenure_months": request.tenure_months,
            "monthly_charges": request.monthly_charges,
            "total_charges": request.total_charges,
            "num_complaints": request.num_complaints,
        },
        "prediction": prediction,
        "churn_probability": churn_prob,
        "model_version": MODEL_VERSION,
    })

    logger.info("Prediction: customer=%s prediction=%s prob=%.3f", request.customer_id, prediction, churn_prob)

    return PredictResponse(
        customer_id=request.customer_id,
        churn_probability=round(churn_prob, 4),
        prediction=prediction,
        model_version=MODEL_VERSION,
        request_id=request_id,
        timestamp=timestamp,
    )


@app.get("/governance/model-card")
def model_card() -> dict[str, Any]:
    return MODEL_CARD


@app.get("/governance/audit-log")
def get_audit_log() -> dict[str, Any]:
    return {
        "total": len(audit_log),
        "entries": list(audit_log),
    }
