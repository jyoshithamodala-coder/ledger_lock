import hashlib,json,sqlite3
from datetime import datetime,timezone
from uuid import uuid4
from .config import DATABASE_PATH
GENESIS="0"*64
def canonical(d): return json.dumps(d,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
def digest(d): return hashlib.sha256(canonical(d)).hexdigest()
def connect():
    c=sqlite3.connect(DATABASE_PATH); c.row_factory=sqlite3.Row
    c.execute("CREATE TABLE IF NOT EXISTS events(sequence INTEGER PRIMARY KEY,record_id TEXT,timestamp TEXT,event_type TEXT,actor_id TEXT,resource_id TEXT,action TEXT,outcome TEXT,previous_hash TEXT,current_hash TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS checkpoints(id INTEGER PRIMARY KEY AUTOINCREMENT,sequence INTEGER,chain_head TEXT,signature TEXT,signing_mode TEXT,created_at TEXT)")
    return c
def list_events():
    with connect() as c: return [dict(x) for x in c.execute("SELECT * FROM events ORDER BY sequence")]
def add_event(p):
    with connect() as c:
        last=c.execute("SELECT sequence,current_hash FROM events ORDER BY sequence DESC LIMIT 1").fetchone()
        seq=last["sequence"]+1 if last else 1; prev=last["current_hash"] if last else GENESIS
        r={"sequence":seq,"record_id":"rec-"+uuid4().hex[:12],"timestamp":datetime.now(timezone.utc).isoformat(),**p,"previous_hash":prev}
        r["current_hash"]=digest(r)
        c.execute("INSERT INTO events VALUES(?,?,?,?,?,?,?,?,?,?)",(r["sequence"],r["record_id"],r["timestamp"],r["event_type"],r["actor_id"],r["resource_id"],r["action"],r["outcome"],r["previous_hash"],r["current_hash"]))
        return r
def verify():
    prev=GENESIS; rows=list_events()
    for i,r in enumerate(rows,1):
        if r["sequence"]!=i or r["previous_hash"]!=prev or digest({k:v for k,v in r.items() if k!="current_hash"})!=r["current_hash"]:
            return {"valid":False,"records_checked":i-1,"failed_sequence":i,"message":"Chain integrity check failed"}
        prev=r["current_hash"]
    return {"valid":True,"records_checked":len(rows),"failed_sequence":None,"message":"Chain integrity verified"}
def save_checkpoint(sig,mode):
    rows=list_events()
    if not rows: raise ValueError("No records")
    with connect() as c:
        cur=c.execute("INSERT INTO checkpoints(sequence,chain_head,signature,signing_mode,created_at) VALUES(?,?,?,?,?)",(rows[-1]["sequence"],rows[-1]["current_hash"],sig,mode,datetime.now(timezone.utc).isoformat()))
        return {"id":cur.lastrowid,"sequence":rows[-1]["sequence"],"chain_head":rows[-1]["current_hash"],"signature":sig,"signing_mode":mode}
def list_checkpoints():
    with connect() as c: return [dict(x) for x in c.execute("SELECT * FROM checkpoints ORDER BY id DESC")]
