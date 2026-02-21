# 🚀 Real-Time Stock Tracker Microservice

A production-style DevOps project demonstrating containerization, CI/CD, Kubernetes deployment, health checks, and horizontal autoscaling.

---

## 🧱 Architecture Overview

Application → Docker → Docker Hub → Kubernetes → HPA → Metrics Server

- FastAPI microservice
- Docker containerization
- GitHub Actions CI/CD
- Docker Hub image registry
- Kubernetes Deployment & Service
- Liveness & Readiness Probes
- Resource requests & limits
- Horizontal Pod Autoscaler (CPU-based)

---

## 🐍 Application

### Endpoints

- `GET /health` → Health check endpoint
- `GET /stocks` → Returns mock stock price

---

## 🐳 Docker

### Build Locally

```bash
docker build -t stock-tracker .
```

### Run Locally

```bash
docker run -p 8000:8000 stock-tracker
```

Access:

```
http://localhost:8000/stocks
```

---

## 🔁 CI/CD (GitHub Actions)

On every push to `main`:

1. Code checkout
2. Docker image build
3. Image push to Docker Hub using secure GitHub Secrets

Secrets used:
- `DOCKER_USERNAME`
- `DOCKER_PASSWORD` (Access Token recommended)

---

## ☸ Kubernetes Deployment

### Apply Deployment

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

### Verify

```bash
kubectl get pods
kubectl get svc
```

---

## ❤️ Health Probes

- Liveness Probe → `/health`
- Readiness Probe → `/health`

Ensures:
- Automatic container restart if unhealthy
- Traffic only routed to ready pods

---

## ⚙ Resource Management

Each pod has:

```yaml
requests:
  cpu: 100m
  memory: 128Mi
limits:
  cpu: 250m
  memory: 256Mi
```

Prevents resource starvation and noisy neighbor issues.

---

## 📈 Horizontal Pod Autoscaler (HPA)

Enabled using CPU metrics:

```bash
kubectl autoscale deployment stock-tracker-deployment --cpu=50% --min=2 --max=4
```

Behavior observed:
- CPU spike → Pods scaled from 2 → 3
- CPU normalized → Scaled back to 2 after stabilization window

---

## 📊 Metrics Server

Enabled via:

```bash
minikube addons enable metrics-server
```

Used by HPA to monitor CPU utilization.

---

## 🧪 Load Testing Example

```bash
kubectl run -i --tty load-generator --rm --image=busybox -- /bin/sh
```

Inside container:

```bash
while true; do wget -q -O- http://stock-tracker-service; done
```

Observe scaling:

```bash
kubectl get hpa -w
kubectl get pods
```

---

## 🛠 Tech Stack

- Python (FastAPI)
- Docker
- GitHub Actions
- Docker Hub
- Kubernetes (Minikube)
- Metrics Server
- Horizontal Pod Autoscaler

---

## 🎯 Project Purpose

This project demonstrates:

- Containerized microservices
- CI/CD automation
- Secure secret management
- Kubernetes orchestration
- Self-healing systems
- Resource governance
- Autoscaling under load

Designed as a production-style DevOps / SRE portfolio project.

---

## 🚀 Future Improvements

- Deploy to EKS
- Add Terraform for Infrastructure as Code
- Add Ingress controller
- Integrate real stock market API

---

## 👨‍💻 Author

Aniket Mishra  
DevOps / SRE Enthusiast