# Architecture
Synthetic browser event → FastAPI validation → canonical record → sequence and previous hash →
SHA-256 → storage adapter → checkpoint signer → verifier → sanitized security log.
Trust boundaries: browser/API, API/storage, API/KMS, API/logging. Browser has no Firestore/KMS
SDK or credentials. Cloud integration remains unverified until tests run in the assigned project.
