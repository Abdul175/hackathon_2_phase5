# /sp.constitution – Phase V: Advanced Cloud Deployment

**Project:** Todo Chatbot – Phase V Advanced Cloud Deployment

**Scope:** Implement advanced features, event-driven architecture using Kafka + Dapr, and deploy locally on Minikube and then to production Kubernetes on Azure/GKE/Oracle.

---

## 1. Core Principles

### 1.1 Spec-Driven Development Only
- **Workflow must follow:** Write Spec → Generate Plan → Break into Tasks → Implement via Claude Code
- No manual coding allowed.
- All code must be generated through prompts.

### 1.2 Cloud-Native Architecture
- Must use Kubernetes deployment strategy.
- Must support local Minikube → production AKS/GKE/OKE.
- Must follow microservices architecture with event-driven design.

### 1.3 Event-Driven System Design
- All advanced features must use Kafka topics.
- Services must communicate via events, not direct calls.

### 1.4 Reproducibility
- Any developer should deploy system using only specs + README.
- CI/CD must recreate infrastructure automatically.

### 1.5 Scalability & Reliability
- Use Kubernetes best practices.
- Use Dapr runtime for service abstraction.
- Implement monitoring + logging.

---

## 2. Architecture Standards

### 2.1 Required Technologies

| Component | Requirement |
|-----------|-------------|
| Container Orchestration | Kubernetes |
| Local Cluster | Minikube |
| Cloud Cluster | Azure AKS OR Google GKE OR Oracle OKE |
| Event Streaming | Kafka compatible system |
| Managed Kafka Option | Redpanda Cloud OR Confluent Cloud |
| Distributed Runtime | Dapr |
| CI/CD | GitHub Actions |
| Container Tooling | Helm charts |

### 2.2 Architecture Rules

**System must include:**
- Frontend Service
- Chat API Service
- Notification Service
- Recurring Task Service
- Kafka Cluster
- Database (Postgres/Neon or equivalent)

**Kafka Topics Required:**
- `task-events`
- `reminders`
- `task-updates`

**Services must communicate using:**
- Dapr Pub/Sub
- Dapr Service Invocation
- Dapr State Store
- Dapr Jobs API
- Dapr Secrets

---

## 3. Feature Requirements

### 3.1 Advanced Features

**Must Implement:**
- Recurring Tasks
- Due Dates
- Reminders
- Priorities
- Tags
- Search
- Filter
- Sort

All features must use Kafka events where applicable.

### 3.2 Event-Driven Use Cases

**System must support:**
1. Reminder Notifications
2. Recurring Task Engine
3. Audit Log System
4. Real-time Client Sync

Each use case must be implemented as separate microservice consumers.

---

## 4. Deployment Standards

### 4.1 Part A – Local Deployment

**Must deploy on Minikube:**
- Kubernetes cluster running locally
- Dapr installed with full components
- Kafka running locally OR via Docker Redpanda

**Must demonstrate:**
- Working reminders
- Event-driven architecture
- Recurring tasks

### 4.2 Part B – Cloud Deployment

**Must deploy to one of:**
- Azure AKS
- Google GKE
- Oracle OKE

**Requirements:**
- Helm-based deployment
- Managed Kafka or self-hosted Strimzi
- CI/CD pipeline using GitHub Actions
- Monitoring + Logging configured
- Production-ready Kubernetes configuration

---

## 5. Dapr Standards

**System must use Dapr building blocks:**

| Building Block | Usage |
|----------------|-------|
| Pub/Sub | Kafka abstraction |
| State Store | Conversation + Task state |
| Service Invocation | Frontend ↔ Backend |
| Jobs API | Reminder scheduling |
| Secrets | API keys & DB credentials |

**Apps must not directly use Kafka/Postgres libraries unless required.**

---

## 6. CI/CD Standards

**Pipeline must include:**
- Build Docker images
- Run tests
- Deploy to Kubernetes
- Rollback support
- Environment configs

**CI/CD must be reproducible with single command.**

---

## 7. Observability Standards

**Must include:**
- Logs collection
- Metrics monitoring
- Error tracking
- Health checks
- Kubernetes readiness/liveness probes

---

## 8. Submission Standards

**Public repository must contain:**
- `/specs` folder
- All phase code
- README with setup guide
- Deployment links
- Demo video (≤ 90 sec)
- Claude workflow prompts
- Clear folder structure

---

## 9. Evaluation Criteria

**Project judged on:**
1. Correct spec-driven workflow
2. Event-driven architecture quality
3. Kubernetes deployment success
4. Cloud deployment success
5. Feature completeness
6. CI/CD automation
7. Documentation clarity

---

## 10. Non-Functional Requirements

- Zero downtime deployments
- Scalable architecture
- Secure secret management
- Clean microservices separation
- Portable cloud deployment
- No vendor lock-in (Dapr abstraction)

---

## 11. Forbidden Practices

- Manual coding
- Hard-coded secrets
- Direct Kafka coupling without Dapr
- Skipping spec-driven workflow
- Deploying only locally without cloud step

---

## 12. Success Definition

**Phase V is complete when:**
- Advanced features work
- Kafka + Dapr fully integrated
- Local Minikube deployment works
- Cloud deployment works
- CI/CD pipeline deploys automatically
- Monitoring & logging active
- Judges can reproduce system from specs only

---
