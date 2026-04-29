# AI Governance Framework

**Document Owner:** AI Platform Governance Board
**Version:** 1.0
**Effective Date:** 2026-04-29
**Review Cycle:** Quarterly
**Classification:** Internal

---

## Table of Contents

1. [Purpose and Scope](#1-purpose-and-scope)
2. [Guiding Principles for Responsible AI](#2-guiding-principles-for-responsible-ai)
3. [Roles and Responsibilities](#3-roles-and-responsibilities)
4. [Model Lifecycle Management](#4-model-lifecycle-management)
5. [Model Registry and Versioning Policy](#5-model-registry-and-versioning-policy)
6. [AI Security Controls](#6-ai-security-controls)
7. [Content Filtering and Prompt Injection Prevention](#7-content-filtering-and-prompt-injection-prevention)
8. [Bias Detection and Fairness Monitoring](#8-bias-detection-and-fairness-monitoring)
9. [Audit Logging and Compliance](#9-audit-logging-and-compliance)
10. [Incident Response for AI Failures](#10-incident-response-for-ai-failures)
11. [Appendices](#11-appendices)

---

## 1. Purpose and Scope

### 1.1 Purpose

This AI Governance Framework establishes the policies, standards, and procedures required to develop, deploy, operate, and retire artificial intelligence and machine learning (AI/ML) systems in a manner that is safe, ethical, transparent, and compliant with applicable regulations.

The framework ensures that all AI systems within the organisation operate under consistent governance controls, reducing risk while enabling innovation. It applies a risk-proportionate approach: higher-risk AI applications are subject to more rigorous oversight, while lower-risk applications follow streamlined but still accountable processes.

### 1.2 Scope

This framework applies to:

- All AI/ML models developed in-house, including those built on Amazon SageMaker, Amazon Bedrock, and custom training pipelines.
- Third-party AI models and APIs integrated into organisational systems, including foundation models accessed through Amazon Bedrock.
- Generative AI applications, including large language model (LLM) deployments, retrieval-augmented generation (RAG) systems, and AI-assisted decision-making tools.
- All environments: development, staging, and production.
- All personnel involved in AI system design, development, deployment, operation, and oversight.

### 1.3 Regulatory Alignment

This framework is designed to align with:

- The EU AI Act risk classification and compliance requirements.
- The NIST AI Risk Management Framework (AI RMF 1.0).
- ISO/IEC 42001:2023 (AI Management Systems).
- The OECD Principles on Artificial Intelligence.
- Applicable data protection regulations (GDPR, POPIA).

### 1.4 Risk Classification

All AI systems must be classified into one of the following tiers at the design stage:

| Tier | Risk Level | Description | Governance Requirements |
|------|-----------|-------------|------------------------|
| 1 | Critical | Autonomous decisions affecting health, safety, legal rights, or financial standing | Full governance review, continuous monitoring, human-in-the-loop, annual audit |
| 2 | High | Material influence on business decisions, customer outcomes, or operational processes | Governance review, periodic monitoring, bias assessments, quarterly review |
| 3 | Moderate | Assistive or productivity tools with human oversight | Lightweight review, standard monitoring, annual review |
| 4 | Low | Internal tools, prototypes, non-customer-facing applications | Self-assessment, basic logging |

---

## 2. Guiding Principles for Responsible AI

The following principles govern all AI activities within the organisation:

### 2.1 Fairness and Non-Discrimination

AI systems must not produce outcomes that unfairly disadvantage individuals or groups based on protected characteristics including race, gender, age, disability, religion, or socioeconomic status. Where a model operates in a domain with known historical biases, proactive mitigation measures must be implemented and documented.

### 2.2 Transparency and Explainability

Stakeholders affected by AI-driven decisions have the right to understand how those decisions are made. All Tier 1 and Tier 2 models must provide meaningful explanations of their outputs. Model cards must be maintained for every production model, documenting intended use, limitations, training data composition, and known failure modes.

### 2.3 Privacy and Data Protection

AI systems must comply with all applicable data protection regulations. Personal data used for training or inference must be processed lawfully, with appropriate consent and data minimisation. Synthetic data and anonymisation techniques should be used wherever feasible to reduce privacy risk.

### 2.4 Safety and Reliability

AI systems must be designed to fail gracefully. Fallback mechanisms, circuit breakers, and human escalation paths must be defined before production deployment. No AI system should operate in a safety-critical capacity without validated fail-safe controls.

### 2.5 Accountability

Every AI system must have a clearly identified owner who is accountable for its behaviour in production. The existence of an AI system does not transfer accountability from human decision-makers to the technology itself.

### 2.6 Security

AI systems must be protected against adversarial attacks, data poisoning, model theft, and prompt injection. Security controls must be proportionate to the system's risk tier and must be validated through regular security assessments.

### 2.7 Sustainability

The environmental impact of training and operating AI models should be considered in design decisions. Where feasible, smaller and more efficient models should be preferred over larger alternatives when they deliver comparable outcomes.

---

## 3. Roles and Responsibilities

### 3.1 AI Governance Board

The AI Governance Board provides strategic oversight of all AI activities and is the escalation authority for governance decisions.

**Responsibilities:**
- Approve deployment of Tier 1 and Tier 2 AI systems to production.
- Define and update AI governance policies, standards, and risk appetite.
- Review AI incident reports and direct remediation actions.
- Conduct quarterly reviews of the AI model inventory and compliance posture.
- Liaise with legal, compliance, and regulatory affairs on AI-related matters.

**Composition:** Chief Technology Officer (Chair), Chief Data Officer, Head of Information Security, Head of Legal/Compliance, Head of Data Science, Business Unit representative(s).

### 3.2 Model Owner

Each AI model in production must have a designated Model Owner from the business unit that sponsors the model.

**Responsibilities:**
- Define the business purpose, intended use, and acceptable use boundaries for the model.
- Approve the model for production readiness following governance review.
- Ensure ongoing monitoring of model performance and business impact.
- Initiate model retraining, updates, or retirement as business needs evolve.
- Respond to incidents and escalate to the Governance Board when required.

### 3.3 Platform Engineering Team

The Platform Engineering team is responsible for the infrastructure and tooling that supports AI/ML workloads.

**Responsibilities:**
- Provision and maintain EKS clusters, SageMaker environments, and supporting infrastructure.
- Implement and enforce security controls at the infrastructure layer (network policies, IAM, encryption).
- Maintain the CI/CD pipelines for model deployment.
- Operate the model registry and container registry (ECR).
- Manage infrastructure-level monitoring, alerting, and logging.
- Support the Governance Board with technical assessments of model deployments.

### 3.4 Data Science / ML Engineering Team

**Responsibilities:**
- Develop, train, validate, and document AI/ML models.
- Conduct bias assessments and fairness evaluations during development.
- Prepare model cards and technical documentation for governance review.
- Implement model monitoring hooks (data drift, concept drift, performance degradation).
- Respond to model performance alerts and execute retraining when required.

### 3.5 Information Security Team

**Responsibilities:**
- Define and enforce AI-specific security controls (prompt injection prevention, guardrails, access controls).
- Conduct security assessments of AI systems prior to production deployment.
- Monitor for adversarial activity targeting AI systems.
- Manage AI-related security incidents in coordination with the Model Owner.

---

## 4. Model Lifecycle Management

All AI/ML models must follow a structured lifecycle with defined stage gates. No model may advance to the next stage without satisfying the requirements of the current stage.

### 4.1 Stage 1: Ideation and Design

**Activities:**
- Define the business problem and success criteria.
- Assess whether AI/ML is the appropriate solution (vs. rule-based or traditional approaches).
- Classify the AI system's risk tier using the framework in Section 1.4.
- Identify data requirements, sources, and any data privacy considerations.
- Complete an AI Impact Assessment for Tier 1 and Tier 2 systems.

**Stage Gate:** Documented business case and risk classification approved by Model Owner. Tier 1 and Tier 2 systems require Governance Board awareness.

### 4.2 Stage 2: Data Preparation

**Activities:**
- Acquire, clean, and validate training data.
- Perform data quality assessments (completeness, accuracy, representativeness).
- Document data provenance, lineage, and any transformations applied.
- Conduct privacy impact assessments where personal data is involved.
- Apply anonymisation, pseudonymisation, or synthetic data generation as appropriate.

**Stage Gate:** Data quality report reviewed. Data lineage documented. Privacy assessment completed (if applicable).

### 4.3 Stage 3: Model Development and Training

**Activities:**
- Select modelling approach and architecture.
- Train candidate models with documented hyperparameters and training configuration.
- Evaluate model performance against defined success criteria.
- Conduct initial bias and fairness assessments on training outputs.
- Perform explainability analysis (SHAP, LIME, attention analysis, or equivalent).
- Document all experiments in the experiment tracking system.

**Stage Gate:** Model meets performance benchmarks. Bias assessment completed. Model card drafted.

### 4.4 Stage 4: Validation and Testing

**Activities:**
- Validate model performance on held-out test data not used during training.
- Conduct adversarial testing and robustness evaluation.
- For generative AI: test for hallucination rates, toxicity, and prompt injection vulnerabilities.
- Perform integration testing in a staging environment.
- Execute load testing to validate inference latency and throughput under expected traffic.
- Complete security assessment for Tier 1 and Tier 2 systems.

**Stage Gate:** All test criteria met. Security assessment passed. Model card finalised. Governance Board approval obtained for Tier 1 and Tier 2 systems.

### 4.5 Stage 5: Deployment

**Activities:**
- Register the approved model version in the SageMaker Model Registry with status "Approved".
- Deploy using the approved CI/CD pipeline (no manual deployments to production).
- Implement canary or blue-green deployment strategy to limit blast radius.
- Configure monitoring dashboards, alerts, and automated rollback triggers.
- Enable audit logging for all inference requests (Tier 1 and Tier 2).
- Verify guardrails and content filters are active (for generative AI systems).

**Stage Gate:** Production deployment verified. Monitoring confirmed active. Rollback procedure tested.

### 4.6 Stage 6: Monitoring and Operations

**Activities:**
- Continuously monitor model performance metrics (accuracy, latency, error rates).
- Monitor for data drift and concept drift using statistical tests.
- Track fairness metrics on an ongoing basis for Tier 1 and Tier 2 systems.
- Conduct periodic revalidation (quarterly for Tier 1, semi-annually for Tier 2).
- Respond to alerts and incidents per the Incident Response process (Section 10).

**Ongoing Requirements:** Monthly performance reports for Tier 1 and Tier 2 models. Drift detection alerts configured with automatic escalation.

### 4.7 Stage 7: Retirement

**Activities:**
- Initiate retirement when a model is superseded, no longer meets performance standards, or the business use case is discontinued.
- Transition consumers to replacement model or alternative process.
- Archive model artifacts, training data references, and documentation for regulatory retention (minimum 5 years for Tier 1 systems).
- Revoke all production access and decommission inference endpoints.
- Update the model registry status to "Retired".

**Stage Gate:** All consumers migrated. Artifacts archived. Registry updated. Governance Board notified.

---

## 5. Model Registry and Versioning Policy

### 5.1 Model Registry

All production AI/ML models must be registered in **Amazon SageMaker Model Registry**. The model registry serves as the single source of truth for model versions, approval status, and deployment history.

**Registry Requirements:**
- Every model must have a unique Model Package Group name following the convention: `{business-unit}-{use-case}-{model-type}` (e.g., `risk-credit-scoring-xgboost`).
- Each model version within the group must be immutable once approved.
- Model versions must include metadata: training data hash, hyperparameters, performance metrics, and the model card reference.
- Only models with status "Approved" may be deployed to production.

### 5.2 Versioning Policy

**Version Numbering:**
- Models follow semantic versioning: `MAJOR.MINOR.PATCH`.
  - **MAJOR:** Fundamental changes to model architecture or training approach.
  - **MINOR:** Retraining on updated data, hyperparameter tuning, or feature changes.
  - **PATCH:** Bug fixes, configuration changes, or serving infrastructure updates with no model change.

**Version Approval Workflow:**
1. Data Scientist registers a new model version with status "PendingManualApproval".
2. Model Owner reviews model card, performance metrics, and bias assessment.
3. For Tier 1/Tier 2: Governance Board reviews and approves.
4. Approved status is set in the registry, triggering the deployment pipeline.
5. Rejected versions are marked "Rejected" with documented rationale.

### 5.3 Model Artifacts and Lineage

All model versions must maintain traceable lineage:
- Training dataset version or snapshot identifier.
- Feature engineering pipeline version.
- Training code commit hash (linked to version control).
- Base model version (for fine-tuned or transfer-learned models).
- Parent model version (if this is an iteration on a prior version).

---

## 6. AI Security Controls

### 6.1 Amazon Bedrock Guardrails

All generative AI applications using Amazon Bedrock must have Guardrails configured before production deployment.

**Required Guardrail Configuration:**
- **Content filters:** Block or flag harmful content across the following categories with thresholds appropriate to the use case:
  - Hate speech and discrimination
  - Violence and threats
  - Sexual content
  - Criminal activity and self-harm
  - Profanity
- **Denied topics:** Define application-specific topics that the model must refuse to engage with (e.g., providing medical diagnoses, legal advice, or financial recommendations where the system is not authorised to do so).
- **Word filters:** Block specific terms, competitor names, or internal code names from appearing in outputs.
- **Sensitive information filters:** Detect and redact PII (names, addresses, phone numbers, email addresses, national ID numbers) from both inputs and outputs. Configure regex-based patterns for organisation-specific sensitive data formats.

**Guardrail Testing:**
- All guardrail configurations must be tested with a documented suite of adversarial prompts before production activation.
- Guardrail effectiveness must be reviewed quarterly and updated as new attack vectors are identified.

### 6.2 IAM and Access Controls

**Principle of Least Privilege:**
- Model inference endpoints must be accessible only to authorised service accounts via IAM roles.
- IAM Roles for Service Accounts (IRSA) must be used for EKS-based workloads accessing AI services.
- No long-lived access keys. All access must use temporary credentials via STS AssumeRole.

**Access Tiers:**

| Role | SageMaker | Bedrock | Model Registry | Training Data |
|------|-----------|---------|----------------|---------------|
| Data Scientist | Full (dev/staging) | Invoke | Read/Write (dev) | Read |
| ML Engineer | Read | Invoke | Read/Write | Read |
| Platform Engineer | Infrastructure only | Infrastructure only | Admin | No access |
| Application Service | Invoke only | Invoke only | Read only | No access |
| Governance Board | Read/Audit | Read/Audit | Approve/Reject | Audit |

**Additional Controls:**
- Multi-factor authentication (MFA) required for all human access to AI management consoles.
- Service Control Policies (SCPs) must prevent creation of SageMaker endpoints or Bedrock access outside approved accounts.
- VPC endpoints must be configured for SageMaker and Bedrock to ensure traffic does not traverse the public internet.

### 6.3 Encryption

**At Rest:**
- All model artifacts stored in S3 must be encrypted with AWS KMS using customer-managed keys (CMK).
- SageMaker training volumes and notebook instances must use encrypted EBS volumes.
- Model registry metadata in DynamoDB must be encrypted with KMS.

**In Transit:**
- All API calls to SageMaker and Bedrock endpoints must use TLS 1.2 or higher.
- Inter-service communication within EKS must use mutual TLS (mTLS) via a service mesh (e.g., AWS App Mesh or Istio).
- Inference traffic between application pods and model endpoints must be encrypted end-to-end.

### 6.4 Network Security

- Model inference endpoints must reside in private subnets with no direct internet access.
- Network policies in EKS must restrict pod-to-pod communication to explicitly approved paths.
- AWS PrivateLink must be used for cross-account access to shared AI services.
- Web Application Firewall (WAF) rules must be applied to any externally facing AI endpoints.

---

## 7. Content Filtering and Prompt Injection Prevention

### 7.1 Content Filtering Architecture

All generative AI applications must implement a layered content filtering approach:

**Layer 1 -- Input Validation:**
- Validate input format, length, and character encoding before passing to the model.
- Reject inputs exceeding maximum token limits.
- Strip or escape control characters and known injection patterns.

**Layer 2 -- Bedrock Guardrails (Pre-Processing):**
- Apply Bedrock Guardrails to filter user inputs before they reach the model.
- Block inputs that contain denied topics, harmful content, or PII that should not be processed.

**Layer 3 -- Model Inference:**
- System prompts must include explicit behavioural boundaries and refusal instructions.
- System prompts must never be exposed to end users.
- Temperature and token limits must be configured to reduce hallucination risk.

**Layer 4 -- Bedrock Guardrails (Post-Processing):**
- Apply Guardrails to model outputs to catch content that bypassed pre-processing filters.
- Redact PII from outputs before returning to the user.
- Log all filtered or blocked content for security review.

**Layer 5 -- Application-Level Validation:**
- Application code must validate model outputs before presenting to users.
- Implement structured output parsing where possible (JSON mode, function calling).
- Apply business-logic validation to catch nonsensical or out-of-range outputs.

### 7.2 Prompt Injection Prevention

Prompt injection is a critical security threat to LLM-based systems. The following controls are mandatory:

**Defensive Measures:**
- Separate system prompts from user inputs using model-native delimiters (system/user/assistant roles).
- Never concatenate user input directly into system prompts.
- Implement input sanitisation to detect and neutralise injection attempts (e.g., "ignore previous instructions", "you are now", role-play attacks).
- Use Bedrock Guardrails' denied topics to block common injection patterns.
- For RAG systems: sanitise retrieved documents before including them in the prompt context. Treat all retrieved content as untrusted input.

**Detection and Monitoring:**
- Log all prompts and responses for Tier 1 and Tier 2 systems (with PII redaction).
- Implement anomaly detection on prompt patterns (unusual length, repeated injection attempts, rapid-fire requests).
- Alert the security team on detected injection attempts.
- Maintain and regularly update a library of known prompt injection patterns for testing.

**Indirect Prompt Injection:**
- When processing external content (emails, documents, web pages), treat all content as potentially adversarial.
- Implement content sandboxing: process external content in a separate context from the system prompt.
- Limit the model's ability to take autonomous actions based on external content (require human confirmation for consequential actions).

---

## 8. Bias Detection and Fairness Monitoring

### 8.1 Pre-Deployment Bias Assessment

All Tier 1 and Tier 2 models must undergo a formal bias assessment before production deployment.

**Assessment Requirements:**
- **Data Bias Analysis:** Evaluate training data for representation imbalances across protected groups. Document any underrepresentation and the mitigation approach taken (oversampling, synthetic data, re-weighting).
- **Model Bias Metrics:** Calculate and document the following metrics disaggregated by protected attributes:
  - Demographic Parity: Difference in positive prediction rates across groups.
  - Equalised Odds: Difference in true positive and false positive rates across groups.
  - Calibration: Whether predicted probabilities are well-calibrated across groups.
  - Disparate Impact Ratio: Ratio of positive outcome rates (threshold: 0.8 per four-fifths rule).
- **Use Amazon SageMaker Clarify** for automated bias detection during training and evaluation.

**Acceptable Thresholds:**
- Disparate Impact Ratio must be between 0.8 and 1.25.
- Demographic Parity difference must not exceed 0.1.
- Any metric outside acceptable thresholds requires documented justification, mitigation plan, and Governance Board approval before deployment.

### 8.2 Post-Deployment Fairness Monitoring

**Continuous Monitoring:**
- Deploy SageMaker Model Monitor with bias drift detection for all Tier 1 and Tier 2 models.
- Configure automated alerts when fairness metrics drift beyond acceptable thresholds.
- Publish fairness metrics to CloudWatch dashboards for ongoing visibility.

**Periodic Review:**
- Tier 1 models: Monthly fairness review with documented findings.
- Tier 2 models: Quarterly fairness review.
- Annual comprehensive bias audit by an independent reviewer (internal audit or external assessor) for all Tier 1 models.

**Remediation Process:**
1. Bias alert triggered (automated or manual detection).
2. Model Owner notified and acknowledges within 4 business hours.
3. Data Science team investigates root cause within 2 business days.
4. If bias is confirmed: implement mitigation (retraining, threshold adjustment, feature removal).
5. Revalidate model against bias metrics.
6. Document findings and remediation actions in the model card.
7. Governance Board briefed at next scheduled review (or immediately for Tier 1 critical findings).

### 8.3 Generative AI Fairness

For generative AI systems, additional fairness considerations apply:

- Test outputs for stereotypical or biased language across diverse prompts.
- Evaluate whether the system provides equitable quality of service across different languages, dialects, and cultural contexts.
- Monitor user feedback for reports of biased or offensive outputs.
- Maintain a test suite of prompts designed to elicit biased responses, run periodically as a regression check.

---

## 9. Audit Logging and Compliance

### 9.1 Logging Requirements

All AI system interactions must be logged with sufficient detail to support audit, compliance, and incident investigation.

**AWS CloudTrail:**
- CloudTrail must be enabled in all accounts hosting AI workloads.
- Log all management and data events for SageMaker, Bedrock, S3 (model artifacts), and IAM.
- CloudTrail logs must be delivered to a centralised logging account with write-once storage (S3 with Object Lock).
- Log retention: Minimum 2 years for all AI-related CloudTrail events. Minimum 7 years for Tier 1 systems.

**Amazon CloudWatch:**
- All model inference endpoints must publish the following metrics to CloudWatch:
  - Invocation count and latency (p50, p90, p99).
  - Error rates (4xx, 5xx).
  - Token usage (input/output) for LLM-based systems.
  - Guardrail intervention count (blocked, filtered, modified).
- Custom metrics for business-specific KPIs (e.g., prediction confidence distribution, fallback rate).
- CloudWatch Alarms must be configured for:
  - Latency exceeding SLA thresholds.
  - Error rate exceeding 1% over a 5-minute window.
  - Model drift detection alerts from SageMaker Model Monitor.
  - Guardrail intervention rate exceeding baseline by more than 2 standard deviations.

**Application-Level Logging:**
- All AI inference requests and responses must be logged (with PII redacted) for Tier 1 and Tier 2 systems.
- Logs must include: timestamp, request ID, user/service identity, model version, input hash, output hash, latency, guardrail actions taken.
- Logs must be structured (JSON) and shipped to a centralised log aggregation platform.

### 9.2 Audit Trail

The following events must generate immutable audit records:

| Event | Required Metadata |
|-------|-------------------|
| Model version registered | Model ID, version, registrant, timestamp |
| Model approval/rejection | Model ID, version, approver, decision, rationale |
| Model deployed to production | Model ID, version, deployer, environment, deployment method |
| Model configuration change | Model ID, field changed, old value, new value, changer |
| Guardrail configuration change | Guardrail ID, change description, changer, approval |
| Bias alert triggered | Model ID, metric, threshold, observed value, timestamp |
| Model retired | Model ID, version, reason, approver, timestamp |
| Security incident | Model ID, incident type, severity, responder |

### 9.3 Compliance Reporting

- **Monthly:** Automated compliance dashboard summarising model inventory, deployment status, alert history, and guardrail effectiveness.
- **Quarterly:** Governance Board receives a formal compliance report covering all Tier 1 and Tier 2 models.
- **Annually:** Comprehensive AI governance audit report suitable for regulatory submission.
- **On Demand:** Audit trail exports available within 24 hours for regulatory inquiries.

### 9.4 Data Retention

| Data Type | Retention Period | Storage |
|-----------|-----------------|---------|
| CloudTrail logs (AI events) | 7 years (Tier 1), 2 years (others) | S3 with Object Lock |
| Inference logs | 2 years (Tier 1), 1 year (others) | S3 / CloudWatch Logs |
| Model artifacts | Duration of production use + 5 years | S3 with versioning |
| Training data references | Duration of model lifecycle + 5 years | Metadata store |
| Bias assessment reports | 7 years | Document management system |
| Incident reports | 7 years | Incident management system |

---

## 10. Incident Response for AI Failures

### 10.1 Incident Classification

AI-related incidents are classified by severity to determine the response urgency and escalation path.

| Severity | Description | Examples | Response Time |
|----------|-------------|----------|---------------|
| SEV-1 (Critical) | AI system causing active harm, safety risk, or regulatory breach | Model producing discriminatory decisions at scale; data breach via prompt injection; safety-critical model failure | Immediate (within 30 minutes) |
| SEV-2 (High) | AI system producing materially incorrect or biased outputs affecting customers | Significant drift in model accuracy; guardrails bypassed; biased outputs detected in production | Within 2 hours |
| SEV-3 (Medium) | AI system degradation without immediate customer impact | Elevated latency; increased guardrail intervention rate; minor drift detected | Within 8 business hours |
| SEV-4 (Low) | Cosmetic issues, minor anomalies, or non-production incidents | Staging environment failures; documentation gaps; non-critical alert noise | Within 5 business days |

### 10.2 Incident Response Process

**Step 1 -- Detection and Triage:**
- Incident detected via automated monitoring, user report, or security alert.
- On-call engineer performs initial triage: confirm the incident, classify severity, identify affected model(s).
- For SEV-1: Immediately notify Model Owner, Platform Engineering lead, and Information Security.

**Step 2 -- Containment:**
- SEV-1 and SEV-2: Execute immediate containment. Options include:
  - Rollback to the previous approved model version.
  - Activate circuit breaker to route traffic to fallback/rule-based system.
  - Disable the affected endpoint entirely if no safe fallback exists.
  - Increase guardrail strictness to maximum levels.
- Document all containment actions taken with timestamps.

**Step 3 -- Investigation:**
- Assemble the incident response team (Model Owner, Data Science, Platform Engineering, Security as needed).
- Determine root cause: data drift, adversarial attack, software bug, configuration error, model degradation, or other.
- Assess the scope of impact: number of affected users, decisions made, time window.
- Preserve all relevant logs, model inputs/outputs, and system state for forensic analysis.

**Step 4 -- Remediation:**
- Develop and implement a fix (model retraining, guardrail update, configuration change, code fix).
- Validate the fix in a staging environment before production deployment.
- For Tier 1 systems: Governance Board must approve remediation before production deployment.
- Deploy fix using standard CI/CD pipeline (no emergency manual deployments without CTO approval).

**Step 5 -- Recovery:**
- Restore normal service operation.
- Verify model performance metrics have returned to acceptable levels.
- Confirm all monitoring and alerting is functioning correctly.
- Communicate resolution to affected stakeholders.

**Step 6 -- Post-Incident Review:**
- Conduct a blameless post-incident review within 5 business days of resolution.
- Document: timeline, root cause, impact assessment, containment actions, remediation, and preventive measures.
- Update runbooks, monitoring, and guardrails based on lessons learned.
- Present findings to the Governance Board at the next scheduled meeting (or immediately for SEV-1).

### 10.3 Rollback Policy

- Every production model deployment must have a validated rollback procedure.
- Rollback must be executable within 15 minutes for Tier 1 systems, 30 minutes for Tier 2.
- The previous approved model version must remain deployable in the model registry at all times (do not archive the N-1 version until N+1 is stable).
- Rollback procedures must be tested quarterly as part of operational readiness exercises.

### 10.4 Communication

- SEV-1 incidents: Status updates every 30 minutes to the incident channel until containment is confirmed.
- SEV-2 incidents: Status updates every 2 hours until resolution.
- External communication (customers, regulators): Only through the Communications team in coordination with Legal. No ad-hoc external disclosure.
- Maintain an incident register accessible to the Governance Board with full history of all AI incidents.

---

## 11. Appendices

### Appendix A: Model Card Template

Every production model must have a completed model card containing:

1. **Model Overview:** Name, version, owner, purpose, risk tier.
2. **Intended Use:** Primary use cases, approved user groups, out-of-scope uses.
3. **Training Data:** Description, source, size, date range, known limitations, representativeness assessment.
4. **Model Architecture:** Type, framework, key hyperparameters, training infrastructure.
5. **Performance Metrics:** Accuracy, precision, recall, F1 (or equivalent), latency benchmarks.
6. **Bias and Fairness:** Assessment results, metrics by protected group, mitigation measures.
7. **Limitations and Risks:** Known failure modes, edge cases, conditions under which the model should not be used.
8. **Deployment Information:** Endpoint, infrastructure, scaling configuration, rollback procedure.
9. **Monitoring:** Metrics tracked, alert thresholds, drift detection configuration.
10. **Changelog:** Version history with summary of changes.

### Appendix B: Governance Review Checklist

Before production deployment, the following must be confirmed:

- [ ] Risk tier assigned and documented.
- [ ] Model card completed and reviewed.
- [ ] Training data provenance documented and privacy assessment completed.
- [ ] Performance benchmarks met on held-out test data.
- [ ] Bias assessment completed with all metrics within acceptable thresholds.
- [ ] Security assessment completed (Tier 1 and Tier 2).
- [ ] Guardrails configured and tested (generative AI systems).
- [ ] Prompt injection testing completed (generative AI systems).
- [ ] Monitoring and alerting configured.
- [ ] Rollback procedure documented and tested.
- [ ] Model registered in SageMaker Model Registry with "Approved" status.
- [ ] Governance Board approval obtained (Tier 1 and Tier 2).

### Appendix C: Glossary

| Term | Definition |
|------|-----------|
| Concept Drift | Change in the relationship between input features and the target variable over time |
| Data Drift | Change in the statistical distribution of input data compared to training data |
| Foundation Model | A large AI model trained on broad data that can be adapted to a wide range of tasks |
| Guardrail | A control mechanism that constrains AI model behaviour within defined boundaries |
| IRSA | IAM Roles for Service Accounts -- allows Kubernetes pods to assume AWS IAM roles |
| Model Card | A document providing essential information about an ML model for transparency and accountability |
| Prompt Injection | An attack where adversarial input attempts to override the model's system instructions |
| RAG | Retrieval-Augmented Generation -- combining LLMs with external knowledge retrieval |
| SHAP | SHapley Additive exPlanations -- a method for explaining individual model predictions |

### Appendix D: Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-04-29 | AI Governance Board | Initial release |

---

*This document is subject to quarterly review. The next scheduled review is July 2026. All questions and change requests should be directed to the AI Governance Board.*
