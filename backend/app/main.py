from fastapi import FastAPI,Depends,Request,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from uuid import uuid4
import json
from .schemas import EventIn
from . import ledger,config
from .security import current_role,require_role
from .signing import get_signer
from .auditlog import emit
app=FastAPI(title="LedgerLock API",version="1.0.0")
app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:5173","https://ledger-lock-2.onrender.com"],allow_credentials=False,allow_methods=["GET","POST"],allow_headers=["Content-Type","X-Demo-Role"])
@app.middleware("http")
async def request_id(request:Request,call_next):
    request.state.request_id=str(uuid4()); response=await call_next(request); response.headers["X-Request-ID"]=request.state.request_id; return response
@app.exception_handler(Exception)
async def safe_error(request:Request,exc:Exception):
    rid=getattr(request.state,"request_id","unavailable")
    emit({"event_type":"application_error","outcome":"failure","correlation_id":rid[:64],"error_category":"unexpected_error"})
    return JSONResponse(500,{"error":"An unexpected error occurred","request_id":rid})
@app.get("/api/status")
def status():
    return {"application":"LedgerLock","environment":config.APP_ENV,"storage_mode":"cloud-configured-not-verified" if config.CLOUD_MODE else "local-demo","signing_mode":"cloud-kms-configured-not-verified" if config.CLOUD_MODE else "local-demo-HMAC","cloud_verified":False,"note":"Configuration is not proof of successful cloud operation."}
@app.get("/api/events")
def events(role=Depends(current_role)):
    require_role(role,"viewer","operator","security_admin"); return ledger.list_events()
@app.post("/api/events")
def create_event(payload:EventIn,role=Depends(current_role)):
    require_role(role,"operator","security_admin"); r=ledger.add_event(payload.model_dump())
    emit({"event_type":"record_created","outcome":"success","correlation_id":"record-create"}); return r
@app.post("/api/verify")
def verify(role=Depends(current_role)):
    require_role(role,"viewer","operator","security_admin"); r=ledger.verify()
    emit({"event_type":"chain_verification","outcome":"success" if r["valid"] else "failure","correlation_id":"verify","verification_result":"pass" if r["valid"] else "fail"}); return r
@app.post("/api/checkpoints")
def checkpoint(role=Depends(current_role)):
    require_role(role,"security_admin")
    result=ledger.verify()
    if not result["valid"]: raise HTTPException(409,detail="Ledger verification failed")
    rows=ledger.list_events()
    if not rows: raise HTTPException(400,detail="No records to checkpoint")
    signer=get_signer(); msg=json.dumps({"sequence":rows[-1]["sequence"],"chain_head":rows[-1]["current_hash"]},sort_keys=True,separators=(",",":")).encode()
    cp=ledger.save_checkpoint(signer.sign(msg),signer.mode); emit({"event_type":"checkpoint_created","outcome":"success","correlation_id":"checkpoint"}); return cp
@app.get("/api/checkpoints")
def checkpoints(role=Depends(current_role)):
    require_role(role,"viewer","operator","security_admin"); return ledger.list_checkpoints()
