# Team6 FastAPI + Google Cloud Firestore Backend

Minimal FastAPI boilerplate with a Google Cloud Firestore (`AsyncClient`) connector.

## Project Structure

```text
backend/
├── .env.example
├── requirements.txt
├── README.md
└── app/
    ├── __init__.py
    ├── config.py   # Environment & GCP settings
    ├── db.py       # Firestore AsyncClient setup & FastAPI `get_db` dependency
    ├── router.py   # Single API router with base `/` endpoint
    └── main.py     # FastAPI app & Firestore lifespan management
```

## Setup & Run Locally

```bash
cd backend
cp .env.example .env
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Interactive docs are available at `http://127.0.0.1:8000/docs`.

## Connecting to Google Cloud Firestore

Configure one of the following in `backend/.env`:

1. **Application Default Credentials (ADC)** (for GCP or local `gcloud` login):
   ```bash
   gcloud auth application-default login
   ```
   Set `GCP_PROJECT_ID="your-gcp-project-id"` in `.env`.

2. **Local Firestore Emulator** (no GCP account required):
   ```bash
   gcloud beta emulators firestore start --host-port=localhost:8080
   ```
   Uncomment `FIRESTORE_EMULATOR_HOST="localhost:8080"` in `.env`.

3. **Service Account JSON Key**:
   Uncomment `GOOGLE_APPLICATION_CREDENTIALS="/absolute/path/to/service-account.json"` and set `GCP_PROJECT_ID` in `.env`.

## Deploying to Google Cloud via Terminal

From `backend/` (with the `gcloud` CLI authenticated and project selected):

```bash
gcloud config set project your-gcp-project-id
gcloud run deploy team6-backend \
  --source . \
  --region asia-northeast1 \
  --set-env-vars GCP_PROJECT_ID=your-gcp-project-id
```
