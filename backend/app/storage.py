from . import config
class FirestoreStorage:
    # Backend-only adapter. Never call Firestore directly from the browser.
    def __init__(self):
        from google.cloud import firestore
        if not config.GCP_PROJECT_ID: raise RuntimeError("GCP_PROJECT_ID missing")
        self.client=firestore.Client(project=config.GCP_PROJECT_ID,database=config.FIRESTORE_DATABASE)
    def put_record(self,record): self.client.collection("ledger_events").document(record["record_id"]).create(record)
    def get_records(self): return [d.to_dict() for d in self.client.collection("ledger_events").order_by("sequence").stream()]
