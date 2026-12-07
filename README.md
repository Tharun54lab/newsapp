# News Channel App (FastAPI) - AWS deployment practice project

A small news API and web page, built to be deployed with:
VPC -> IAM -> EC2 + Auto Scaling -> Application Load Balancer -> CodePipeline (GitHub -> CodeBuild -> CodeDeploy)

## Folder map

| Path | Purpose |
|---|---|
| `app/` | FastAPI application (`main.py`) and sample articles (`data.py`) |
| `tests/` | Automated tests, run by CodeBuild on every push |
| `buildspec.yml` | Tells CodeBuild how to test and package the app |
| `appspec.yml` | Tells CodeDeploy where to copy files and which scripts to run |
| `scripts/` | Deployment hooks (install, start, validate) |
| `systemd/newsapp.service` | Runs the app as a service on port 8000 |
| `infra/user-data.sh` | Paste into the launch template to install the CodeDeploy agent |

`appspec.yml` and `buildspec.yml` must stay in the **root** of the repository.

## Run locally (optional)

    python3 -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements-dev.txt
    pytest -q
    uvicorn app.main:app --reload --port 8000

Open http://localhost:8000 (page) and http://localhost:8000/docs (API docs).

## Endpoints

- `GET /` - news page
- `GET /health` - health check (used by the load balancer)
- `GET /api/news?category=Sports&limit=5` - list articles
- `GET /api/news/{id}` - one article
- `GET /api/categories` - categories
- `GET /api/info` - which EC2 instance answered
