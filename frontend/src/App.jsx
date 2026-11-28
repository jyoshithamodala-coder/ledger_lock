import React,{useEffect,useState}from'react';
const API='https://ledger-lock.onrender.com/api';
const DEMO_USERNAME='ledgerlock';
const DEMO_PASSWORD='demo@123';
export default function App(){
 const [authenticated,setAuthenticated]=useState(()=>sessionStorage.getItem('ledgerlock_demo_auth')==='yes');
 if(!authenticated) return <Login onLogin={()=>{sessionStorage.setItem('ledgerlock_demo_auth','yes');setAuthenticated(true)}}/>;
 return <MainApp onLogout={()=>{sessionStorage.removeItem('ledgerlock_demo_auth');setAuthenticated(false)}}/>;
}
function Login({onLogin}){
 const [username,setUsername]=useState(''),[password,setPassword]=useState(''),[error,setError]=useState('');
 function submit(e){e.preventDefault();if(username===DEMO_USERNAME&&password===DEMO_PASSWORD){setError('');onLogin()}else setError('Incorrect username or password. Please try again.')}
 return <div className="login-screen"><div className="login-card"><div className="login-brand">◈ <span>LEDGERLOCK<small>SECURE AUDIT SYSTEM</small></span></div><div className="login-kicker">DEMO ENVIRONMENT</div><h1>Welcome back</h1><p>Sign in to access the tamper-evident audit workspace.</p><form onSubmit={submit}><label>Username<input autoComplete="username" value={username} onChange={e=>setUsername(e.target.value)} placeholder="Enter username" required/></label><label>Password<input type="password" autoComplete="current-password" value={password} onChange={e=>setPassword(e.target.value)} placeholder="Enter password" required/></label>{error&&<div className="login-error">{error}</div>}<button type="submit">Sign in <span>→</span></button></form><div className="login-note">Demo access only · Synthetic data environment</div></div></div>
}
function MainApp({onLogout}){
 const [role,setRole]=useState('operator'),[tab,setTab]=useState('Overview'),[events,setEvents]=useState([]),[cps,setCps]=useState([]),[status,setStatus]=useState({}),[result,setResult]=useState(null),[msg,setMsg]=useState('');
 const [form,setForm]=useState({event_type:'RECORD_CREATED',actor_id:'synthetic-user-01',resource_id:'resource-demo-01',action:'create',outcome:'success'});
 const headers={'Content-Type':'application/json','X-Demo-Role':role};
 async function api(path,opts={}){let r=await fetch(API+path,{...opts,headers:{...headers,...opts.headers}}),d=await r.json();if(!r.ok)throw Error(d.detail||d.error||'Request failed');return d}
 async function load(){try{let [e,c,s]=await Promise.all([api('/events'),api('/checkpoints'),api('/status')]);setEvents(e);setCps(c);setStatus(s);setMsg('')}catch{setMsg('Backend unavailable — start FastAPI on port 8000.')}}
 useEffect(()=>{load()},[role]);
 async function run(fn){try{await fn();await load()}catch(e){setMsg(e.message)}}
 const nav=['Overview','Audit ledger','Checkpoints','Verification','Security posture'];
 return <div className="layout"><aside><div className="logo">◈ <span>LEDGERLOCK<small>SECURE AUDIT SYSTEM</small></span></div><div className="env">● DEMO ENVIRONMENT</div><label>WORKSPACE</label>{nav.map(n=><button className={tab===n?'sel':''} onClick={()=>setTab(n)}>{n}</button>)}<footer>SKILL LAB PROJECT 11<br/>SYNTHETIC DATA ONLY</footer></aside><main><header><div><small>Workspace / {tab}</small><h1>{tab==='Overview'?'Security overview':tab}</h1></div><div className="header-actions"><button className="logout" onClick={onLogout}>Log out</button><span>DEMO ROLE</span> <select value={role} onChange={e=>setRole(e.target.value)}><option>viewer</option><option>operator</option><option>security_admin</option></select></div></header>{msg&&<p className="notice">{msg}</p>}<section className="hero"><small>TAMPER-EVIDENT AUDIT TRAIL</small><h2>Integrity you can verify.</h2><p>Record controlled events, verify the hash chain and create signed checkpoints.</p></section>
 {tab==='Overview'&&<><div className="stats"><Card label="Audit records" value={events.length}/><Card label="Checkpoints" value={cps.length}/><Card label="Storage" value={status.storage_mode||'Loading'}/><Card label="Cloud verified" value="No"/></div><section className="panel"><h3>Recent audit activity</h3><Records rows={events.slice(-5).reverse()}/></section></>}
 {tab==='Audit ledger'&&<section className="panel"><h3>Create synthetic event</h3><form onSubmit={e=>{e.preventDefault();run(()=>api('/events',{method:'POST',body:JSON.stringify(form)}))}} className="form">{Object.keys(form).map(k=><label>{k.replace('_',' ')}<input value={form[k]} onChange={e=>setForm({...form,[k]:e.target.value})}/></label>)}<button disabled={!['operator','security_admin'].includes(role)}>Create event</button></form><Records rows={[...events].reverse()}/></section>}
 {tab==='Checkpoints'&&<section className="panel"><h3>Signed checkpoints</h3><p>Creation requires the security_admin demo role. Local HMAC is not Cloud KMS.</p><button disabled={role!=='security_admin'||!events.length} onClick={()=>run(()=>api('/checkpoints',{method:'POST'}))}>Create checkpoint</button>{cps.map(c=><pre>#{c.id} · seq {c.sequence} · {c.signing_mode}{'\n'}{c.chain_head}</pre>)}</section>}
 {tab==='Verification'&&<section className="panel"><h3>Chain integrity</h3><button onClick={()=>run(async()=>setResult(await api('/verify',{method:'POST'})))}>Verify complete chain</button>{result&&<p className={result.valid?'good':'bad'}>{result.message} · {result.records_checked} records checked</p>}</section>}
 {tab==='Security posture'&&<section className="panel"><h3>Security controls</h3>{['Browser communicates with FastAPI only','Server-side validation and synthetic IDs','Checkpoint endpoint role restricted','Allowlisted sanitized security logs','Generic unexpected error response','Cloud status is not marked verified without evidence'].map(x=><p>✓ &nbsp;{x}</p>)}</section>}
 <div className="foot">LedgerLock · Local demo unless cloud operations are separately verified.</div></main></div>
}
function Card({label,value}){return <div className="card"><small>{label}</small><b>{value}</b></div>}
function Records({rows}){return <div className="scroll"><table><thead><tr><th>SEQ</th><th>EVENT</th><th>ACTOR</th><th>OUTCOME</th><th>HASH</th></tr></thead><tbody>{rows.map(r=><tr><td>{r.sequence}</td><td>{r.event_type}</td><td>{r.actor_id}</td><td>{r.outcome}</td><td><code>{r.current_hash?.slice(0,20)}…</code></td></tr>)}</tbody></table>{!rows.length&&<p className="empty">No synthetic events yet.</p>}</div>}
