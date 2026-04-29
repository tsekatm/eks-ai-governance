# EKS AI Governance Platform

FastAPI service deployed on Amazon EKS demonstrating end-to-end AI governance:
inference endpoint, model card, audit logging, and Helm-packaged deployment with HPA.

> **Source code**: [github.com/tsekatm/eks-ai-governance](https://github.com/tsekatm/eks-ai-governance)

## Architecture

```
Client
  └── POST /predict → FastAPI (ai-governance-platform)
                           │
                           ├── LogisticRegression inference
                           ├── In-memory audit log
                           └── Response: churn_probability, prediction, request_id

Kubernetes (EKS)
  ├── Helm chart       → Deployment, Service, HPA (2–10 replicas, CPU/mem targets)
  ├── Raw manifests    → k8s/ (deployment, service, ingress, hpa, configmap)
  └── Terraform        → VPC, EKS cluster, node groups, IAM OIDC

Governance Layer
  ├── GET /governance/model-card   → version, metrics, fairness, EU AI Act tier
  └── GET /governance/audit-log   → per-prediction audit trail
```

## Tech Stack

| Layer | Technology |
|---|---|
| Application | FastAPI (Python 3.12) |
| Inference | scikit-learn LogisticRegression |
| Container | Docker multi-stage build (non-root, 146 MB) |
| Orchestration | Amazon EKS |
| Package Management | Helm 3 |
| Infrastructure as Code | Terraform |
| Autoscaling | Kubernetes HPA (CPU + memory) |

## Project Structure

```
.
├── app/
│   └── main.py               # FastAPI: /predict, /governance/*, /healthz, /ready
├── tests/
│   └── test_app.py           # 23 unit tests (TDD)
├── k8s/                      # Raw Kubernetes manifests
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── hpa.yaml
│   ├── configmap.yaml
│   └── ingress.yaml
├── helm/                     # Helm chart
│   ├── Chart.yaml
│   ├── values.yaml
│   └── templates/
│       ├── _helpers.tpl
│       ├── deployment.yaml
│       ├── service.yaml
│       └── hpa.yaml
├── terraform/                # EKS cluster infrastructure
│   ├── main.tf
│   └── variables.tf
├── docs/
│   └── AI_GOVERNANCE_FRAMEWORK.md
├── Dockerfile                # Multi-stage build
└── requirements.txt
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/predict` | Churn inference — returns probability, prediction, request_id |
| `GET` | `/governance/model-card` | Model metadata: version, metrics, fairness, governance tier |
| `GET` | `/governance/audit-log` | Full audit trail of all predictions |
| `GET` | `/healthz` | Liveness probe |
| `GET` | `/ready` | Readiness probe |

### Predict request / response

```json
// POST /predict
{
  "customer_id": "cust-001",
  "tenure_months": 24.0,
  "monthly_charges": 65.0,
  "total_charges": 1560.0,
  "num_complaints": 0
}

// 200 OK
{
  "customer_id": "cust-001",
  "churn_probability": 0.0821,
  "prediction": "retain",
  "model_version": "1.0.0",
  "request_id": "a3f2...",
  "timestamp": "2026-04-29T14:00:00+00:00"
}
```

## Getting Started

### Run tests

```bash
pip install -r requirements.txt
python -m pytest tests/ -v
# Expected: 23 passed
```

### Build Docker image

```bash
docker build --platform linux/amd64 -t ai-governance-platform:local .
# Result: 146MB image
```

### Run locally

```bash
docker run -p 8080:8080 ai-governance-platform:local
curl http://localhost:8080/healthz
```

### Lint Helm chart

```bash
helm lint ./helm/
# Expected: 1 chart(s) linted, 0 chart(s) failed
```

### Deploy to EKS

```bash
# 1. Provision infrastructure
cd terraform && terraform init && terraform apply

# 2. Update kubeconfig
aws eks update-kubeconfig --name <cluster-name> --region eu-west-1

# 3. Deploy with Helm
helm install ai-platform ./helm -f helm/values.yaml

# 4. Verify
kubectl get pods && kubectl get hpa
```

## Test Results

```
tests/test_app.py::TestHealthEndpoints::test_healthz_returns_200 PASSED
tests/test_app.py::TestHealthEndpoints::test_healthz_status_ok PASSED
tests/test_app.py::TestHealthEndpoints::test_ready_returns_200 PASSED
tests/test_app.py::TestHealthEndpoints::test_ready_status_ready PASSED
tests/test_app.py::TestPredictEndpoint::test_predict_returns_200 PASSED
tests/test_app.py::TestPredictEndpoint::test_predict_response_contains_customer_id PASSED
tests/test_app.py::TestPredictEndpoint::test_predict_response_contains_churn_probability PASSED
tests/test_app.py::TestPredictEndpoint::test_predict_response_prediction_is_churn_or_retain PASSED
tests/test_app.py::TestPredictEndpoint::test_predict_response_contains_model_version PASSED
tests/test_app.py::TestPredictEndpoint::test_predict_response_contains_request_id PASSED
tests/test_app.py::TestPredictEndpoint::test_predict_missing_field_returns_422 PASSED
tests/test_app.py::TestPredictEndpoint::test_high_risk_customer_predicts_churn PASSED
tests/test_app.py::TestPredictEndpoint::test_low_risk_customer_predicts_retain PASSED
tests/test_app.py::TestAuditLog::test_audit_log_empty_initially PASSED
tests/test_app.py::TestAuditLog::test_audit_log_records_prediction PASSED
tests/test_app.py::TestAuditLog::test_audit_log_entry_contains_customer_id PASSED
tests/test_app.py::TestAuditLog::test_audit_log_entry_contains_prediction PASSED
tests/test_app.py::TestAuditLog::test_audit_log_total_count PASSED
tests/test_app.py::TestModelCard::test_model_card_returns_200 PASSED
tests/test_app.py::TestModelCard::test_model_card_contains_version PASSED
tests/test_app.py::TestModelCard::test_model_card_contains_metrics PASSED
tests/test_app.py::TestModelCard::test_model_card_contains_fairness PASSED
tests/test_app.py::TestModelCard::test_model_card_contains_governance_tier PASSED
──────────────────────────────────────────────
Total                                23 passed
```

## AI Governance

See [docs/AI_GOVERNANCE_FRAMEWORK.md](docs/AI_GOVERNANCE_FRAMEWORK.md) for the complete framework covering:
- Model lifecycle and registry policy
- EU AI Act / NIST AI RMF alignment
- Bias detection and fairness monitoring
- Audit logging and compliance
- Incident response procedures

### Model Card snapshot

| Field | Value |
|-------|-------|
| Model ID | `telecom-churn-v1` |
| Version | `1.0.0` |
| Type | LogisticRegression |
| Accuracy | 0.89 |
| ROC-AUC | 0.92 |
| Demographic parity diff | 0.03 |
| Governance tier | Medium Risk |
| EU AI Act | Limited Risk |

## Author

**Tebogo Tseka** — Cloud Solutions Architect & ML Engineer
GitHub: [@tsekatm](https://github.com/tsekatm) | Blog: [tebogosacloud.blog](https://tebogosacloud.blog)
