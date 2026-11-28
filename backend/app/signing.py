import base64,hashlib,hmac
from . import config
class LocalDemoSigner:
    mode="local-demo-HMAC-NOT-CLOUD-KMS"
    def sign(self,msg): return base64.b64encode(hmac.new(config.LOCAL_DEMO_SIGNING_SECRET.encode(),msg,hashlib.sha256).digest()).decode()
class CloudKmsSigner:
    mode="google-cloud-kms-asymmetric"
    def __init__(self):
        from google.cloud import kms
        if not all([config.GCP_PROJECT_ID,config.GCP_REGION,config.KMS_KEYRING,config.KMS_KEY]): raise RuntimeError("KMS configuration incomplete")
        self.client=kms.KeyManagementServiceClient()
        self.version=self.client.crypto_key_version_path(config.GCP_PROJECT_ID,config.GCP_REGION,config.KMS_KEYRING,config.KMS_KEY,config.KMS_KEY_VERSION)
    def sign(self,msg):
        digest=hashlib.sha256(msg).digest()
        return base64.b64encode(self.client.asymmetric_sign(request={"name":self.version,"digest":{"sha256":digest}}).signature).decode()
    def public_key_pem(self): return self.client.get_public_key(request={"name":self.version}).pem
def get_signer(): return CloudKmsSigner() if config.CLOUD_MODE else LocalDemoSigner()
