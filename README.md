# Azure Container workflow App

A lightweight, cloud-native REST API built with **FastAPI** and deployed on **Azure Container Apps** via a fully automated **GitHub Actions CI/CD pipeline**.
It demonstrates best practices for containerized app development — including automated testing, image vulnerability scanning, and seamless deployment to Azure.

---

## Features

* **FastAPI-powered microservice** — lightweight and blazing fast
* **CRUD API** for creating and retrieving notes
* **Health and readiness endpoints** for observability
* **Containerized with Docker** and stored in **Azure Container Registry (ACR)**
* **Deployed on Azure Container Apps** (scales to zero for cost efficiency)
* **Automated CI/CD** with GitHub Actions:

  * Build & test Python app
  * Scan Docker image with Trivy
  * Push to ACR
  * Deploy to Azure Container Apps

---

## Tech Stack

| Category           | Tool/Service                   |
| ------------------ | ------------------------------ |
| Language           | Python 3.11                    |
| Framework          | FastAPI                        |
| Cloud              | Microsoft Azure                |
| Deployment         | Azure Container Apps           |
| CI/CD              | GitHub Actions                 |
| Container Registry | Azure Container Registry (ACR) |
| Image Scanning     | Trivy                          |
| Infrastructure     | Azure CLI                      |
| Package Management | pip                            |

---

## Project Structure

```
Azure-Container-workflow/
├── app/
│   ├── main.py            # FastAPI application
│   └── requirements.txt   # Python dependencies
├── k8s/                   # (Legacy) Kubernetes manifests
├── .github/
│   └── workflows/
│       └── ci-cd.yml      # GitHub Actions pipeline
├── Dockerfile
├── README.md
└── .gitignore
```

---

## ⚙️ Local Development

### 1. Clone the repository

```bash
git clone https://github.com/wcassw/Azure-Container-workflow.git
cd Azure-Container-workflow
```

### 2. Set up a Python environment

```bash
python -m venv venv
source venv/bin/activate  # (Linux/Mac)
venv\Scripts\activate     # (Windows)
```

### 3. Install dependencies

```bash
pip install -r app/requirements.txt
```

### 4. Run locally

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Visit: **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

---

## Running Tests

```bash
pytest -q
```

---

## Build & Run with Docker

```bash
docker build -t Azure-Container-workflow:latest .
docker run -d -p 8000:8000 py-guardian:latest
```

Visit: **[http://localhost:8000](http://localhost:8000)**

---

## Deployment – Azure Container Apps

The GitHub Actions workflow automates deployment, but you can also deploy manually:

```bash
# Log in to Azure
az login

# Create resource group (if needed)
az group create -n Azure-Container-workflow-rg -l <region>

# Create Container Apps environment
az containerapp env create -n Azure-Container-workflow-env -g Azure-Container-workflow-rg -l <region>

# Deploy container
az containerapp create \
  -n Azure-Container-workflow \
  -g Azure-Container-workflow-rg \
  --image <your_acr>.azurecr.io/Azure-Container-workflow:<tag> \
  --environment Azure-Container-workflow-env \
  --ingress external \
  --target-port 8000 \
  --registry-server <your_acr>.azurecr.io \
  --registry-username <your_acr> \
  --registry-password <acr_password>
```

Once deployed, your app will be available at:

```
https://Azure-Container-workflow.<region>.azurecontainerapps.io/
```

---

## CI/CD Workflow Overview

The GitHub Actions pipeline performs:

1. **Checkout code**
2. **Install dependencies & run tests**
3. **Build Docker image**
4. **Scan vulnerabilities (Trivy)**
5. **Push to Azure Container Registry**
6. **Deploy to Azure Container Apps**

The workflow file:
`.github/workflows/ci-cd.yml`

---

## 🧭 API Endpoints

| Endpoint           | Method | Description           |
| ------------------ | ------ | --------------------- |
| `/`                | GET    | Root welcome route    |
| `/healthz`         | GET    | Health check endpoint |
| `/readyz`          | GET    | Readiness probe       |
| `/notes`           | GET    | List all notes        |
| `/notes`           | POST   | Create a new note     |
| `/notes/{note_id}` | GET    | Get note by ID        |

### Example Request

```bash
curl -X POST "https://<app-url>/notes" \
  -H "Content-Type: application/json" \
  -d '{"title": "Hello", "body": "From Azure-Container-workflow"}'
```
