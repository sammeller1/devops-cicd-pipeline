# devops-cicd-pipeline

A production-style CI/CD pipeline built with GitHub Actions, Docker, and Python — demonstrating automated testing, security scanning, containerization, and deployment workflows.

---

## Pipeline Overview

```
Push / PR
    │
    ▼
┌─────────────────┐
│  Lint & Scan    │  flake8 + Bandit + Safety
│  (all branches) │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Run Tests     │  pytest + coverage report
│                 │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Build & Scan   │  Docker build + Trivy vulnerability scan
│  Docker Image   │
└────────┬────────┘
         │  (main branch only)
         ▼
┌─────────────────┐
│    Deploy       │  Health check + post-deploy verification
│   Production    │
└─────────────────┘
```

---

## Pipeline Stages

### 1. Lint & Security Scan
- **flake8** — Python style and syntax validation
- **Bandit** — Static security analysis for Python code
- **Safety** — Dependency vulnerability check against known CVEs

### 2. Test
- **pytest** — Unit tests with verbose output
- **Coverage** — Enforces minimum 70% code coverage
- **Artifacts** — Coverage report uploaded for review

### 3. Build Docker Image
- **Multi-stage Dockerfile** — Minimal production image, non-root user
- **Docker Buildx** — Layer caching via GitHub Actions cache
- **Trivy** — Container image vulnerability scanning
- **Metadata** — SHA-tagged images for full traceability

### 4. Deploy (main branch only)
- Environment protection gates
- Post-deploy health check verification
- Staged rollout pattern — verify before promoting

---

## Git Workflow

```
main          ──────────────●──────────────────●──
                           ↑                   ↑
develop       ──────●──────┘────●──────────────┘
                    ↑           ↑
feature/*     ──────┘     ──────┘
```

- `main` — production only, protected branch, requires PR + review
- `develop` — integration branch, CI runs on every push
- `feature/*` — short-lived branches, PR required to merge to develop
- Hotfixes cut from `main`, merged back to both `main` and `develop`

---

## Branch Protection Rules

- Require PR before merging to `main`
- Require all CI checks to pass
- Require at least 1 approving review
- No direct pushes to `main`

---

## Project Structure

```
devops-cicd-pipeline/
├── .github/
│   └── workflows/
│       └── ci-cd.yml        # Full pipeline definition
├── app/
│   └── main.py              # Flask application
├── tests/
│   └── test_app.py          # pytest test suite
├── Dockerfile               # Multi-stage, non-root build
├── requirements.txt
└── README.md
```

---

## Run Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/ -v --cov=app

# Build Docker image
docker build -t devops-app .

# Run container
docker run -p 5000:5000 devops-app

# Verify
curl http://localhost:5000/health
```

---

## Skills Demonstrated

`GitHub Actions` `CI/CD` `Docker` `Python` `pytest` `Bandit` `Trivy` `GitFlow` `Branch Protection` `Security Scanning` `Infrastructure as Code`
