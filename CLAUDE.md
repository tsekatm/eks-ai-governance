# EKS AI Governance Platform

FastAPI service deployed on AWS EKS with Helm, demonstrating AI governance patterns:
model versioning, explainability endpoints, bias monitoring hooks, audit logging,
and Bedrock Guardrails integration.

## Scope

- `app/` — FastAPI application (inference endpoint, governance endpoints, health check)
- `Dockerfile` — Multi-stage build (builder + production, non-root user)
- `k8s/` — Kubernetes manifests (deployment, service, ingress, HPA, configmap)
- `helm/` — Helm chart for parameterised deployments
- `terraform/` — VPC, EKS cluster, node groups, IAM OIDC
- `docs/AI_GOVERNANCE_FRAMEWORK.md` — Comprehensive governance framework document

## Workflow

Inherit TBT workflow from parent CLAUDE.md.

{{include:../CLAUDE.md}}
