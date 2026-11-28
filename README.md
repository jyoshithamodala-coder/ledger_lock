# LedgerLock
Complete starter project for the LedgerLock Skill Lab: React dashboard + FastAPI API, SHA-256
hash-linked synthetic audit records, checkpoints, role-gated signing, sanitized logs, local mode,
and Google Cloud adapter scaffolding.

## Run locally
Backend (Python 3.11+):
```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Frontend (Node 20+):
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:5173. API docs: http://127.0.0.1:8000/docs.

## Honest cloud status
The local SQLite/HMAC demo is runnable. Firestore, Cloud KMS and Cloud Logging adapters are
included but require the team's assigned GCP project, Floci/identity setup, APIs, IAM and ADC.
No cloud operation is claimed verified by this ZIP. Never commit credentials or service-account
JSON. Use ADC/workload identity; do not download or share private keys. Cloud integration must be
verified with synthetic records and sanitized evidence before claiming success.

## Security notes
Browser -> FastAPI only; no browser Firestore/KMS SDK. Checkpoint creation requires the
security_admin demo role. Demo role selection is NOT production authentication; replace it with
the team's approved Floci identity integration before deployment. Logs use an allowlist.
Unexpected errors return a generic message and request ID. Only synthetic identities/resources
are accepted. Cloud runtime IAM must be least privilege and separate from key administration.
