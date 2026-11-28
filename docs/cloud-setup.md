# Cloud setup checklist
1. Confirm assigned GCP project and Floci identity access with the coordinator.
2. Enable Firestore, Cloud KMS and Cloud Logging APIs only after approval.
3. Use ADC/workload identity; never commit/download service-account JSON.
4. Runtime identity: narrowly scoped Firestore data access, KMS asymmetric signing on the
   designated key version, public-key retrieval, and log entry creation only.
5. Separate key administration from runtime. No Owner/Editor role for runtime.
6. Verify Firestore create/ordered read, KMS sign/public-key retrieval/signature verification,
   and Cloud Logging writes with synthetic records.
7. Store sanitized evidence; distinguish configured from verified.
