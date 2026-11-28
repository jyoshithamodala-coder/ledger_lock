from fastapi import Header, HTTPException
def current_role(x_demo_role: str=Header(default="viewer")):
    if x_demo_role not in {"viewer","operator","security_admin"}:
        raise HTTPException(403,detail="Access denied")
    return x_demo_role
def require_role(role,*allowed):
    if role not in allowed:
        raise HTTPException(403,detail="Access denied")
