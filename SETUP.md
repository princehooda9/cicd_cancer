# Setup Guide

## 1. Branches (each teammate pushes from their own account)
Copy the new files into your local clone of the repo, then:

| Branch | Owner | Files |
|---|---|---|
| model-training | Teammate 1 | `api/`, `requirements.txt` |
| testing-api | Teammate 2 | `tests/test_api.py`, `frontend/` |
| devops-deploy | Teammate 3 | `Dockerfile`, `.dockerignore`, `.github/workflows/ci-cd.yml`, `SETUP.md` |

Each teammate runs:
```bash
git checkout main && git pull
git checkout -b <branch>
git add <your files>
git commit -m "<what you added>"
git push -u origin <branch>
```
Open a Pull Request into `main` on GitHub. Merge in order:
model-training → testing-api → devops-deploy.

## 2. Docker Hub
1. Create an account at hub.docker.com.
2. Account Settings → Personal access tokens → create one (Read & Write).

## 3. Render (first deploy)
1. Push the image once (after merging, CI does this automatically).
2. render.com → New → Web Service → Existing Image →
   `docker.io/<dockerhub-username>/cancer-classifier:latest` → Free plan.
3. Settings → copy the **Deploy Hook** URL and the app URL.

## 4. GitHub secrets (repo → Settings → Secrets → Actions)
| Name | Value |
|---|---|
| DOCKERHUB_USERNAME | Docker Hub username |
| DOCKERHUB_TOKEN | Docker Hub token |
| RENDER_DEPLOY_HOOK | Render deploy hook URL |
| RENDER_APP_URL | e.g. https://cancer-classifier.onrender.com |

## Pipeline
push/PR → Lint → Test → (main only) Build & push image → Deploy to Render → Health check

## Run locally
```bash
pip install -r requirements.txt
python app.py
uvicorn api.main:app --reload   # http://localhost:8000
```
Note: Render free tier sleeps after 15 min idle; open the site once before the demo.
