import os
from dotenv import load_dotenv
load_dotenv()
APP_ENV=os.getenv("APP_ENV","local")
CLOUD_MODE=os.getenv("CLOUD_MODE","disabled").lower()=="enabled"
DATABASE_PATH=os.getenv("DATABASE_PATH","./ledgerlock.db")
GCP_PROJECT_ID=os.getenv("GCP_PROJECT_ID","")
FIRESTORE_DATABASE=os.getenv("FIRESTORE_DATABASE","(default)")
GCP_REGION=os.getenv("GCP_REGION","")
KMS_KEYRING=os.getenv("KMS_KEYRING","")
KMS_KEY=os.getenv("KMS_KEY","")
KMS_KEY_VERSION=os.getenv("KMS_KEY_VERSION","1")
CLOUD_LOG_NAME=os.getenv("CLOUD_LOG_NAME","ledgerlock-security")
LOCAL_DEMO_SIGNING_SECRET=os.getenv("LOCAL_DEMO_SIGNING_SECRET","local-demo-only-change-me")
