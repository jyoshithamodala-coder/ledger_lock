import json,logging,re
from . import config
ALLOWED={"event_type","outcome","correlation_id","verification_result","error_category"}
SAFE=re.compile(r"^[A-Za-z0-9_.:-]{1,64}$")
logging.basicConfig(level=logging.INFO); logger=logging.getLogger("ledgerlock.security")
def safe_fields(fields):
    out={}
    for k,v in fields.items():
        if k in ALLOWED and isinstance(v,str) and SAFE.fullmatch(v) and not re.search(r"password|secret|token|credential|private.?key|bearer",v,re.I): out[k]=v
    return out
def emit(fields):
    clean=safe_fields(fields)
    if config.CLOUD_MODE:
        from google.cloud import logging as cloud_logging
        cloud_logging.Client(project=config.GCP_PROJECT_ID).logger(config.CLOUD_LOG_NAME).log_struct(clean,severity="INFO")
    else: logger.info(json.dumps(clean,sort_keys=True))
