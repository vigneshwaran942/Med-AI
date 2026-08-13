from fastapi import Depends, HTTPException, Request
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from .db import SessionLocal, User, pwd_context
import base64

security = HTTPBasic()

def get_current_user(credentials: HTTPBasicCredentials = Depends(security)):
    db = SessionLocal()
    user = db.query(User).filter(User.username == credentials.username).first()
    db.close()
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    # Safely verify password, handling invalid hashes
    try:
        if pwd_context.verify(credentials.password, user.hashed_password):
            return user
    except Exception:
        pass
    
    raise HTTPException(status_code=401, detail="Invalid credentials")

def get_user_from_request(request: Request):
    """Return a User if Authorization: Basic <token> is present and valid, else None."""
    auth = request.headers.get("authorization")
    if not auth:
        return None
    parts = auth.split(None, 1)
    if len(parts) != 2 or parts[0].lower() != "basic":
        return None
    token = parts[1]
    try:
        decoded = base64.b64decode(token).decode("utf-8")
    except Exception:
        return None
    if ":" not in decoded:
        return None
    username, password = decoded.split(":", 1)
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.username == username).first()
    finally:
        db.close()
    if not user:
        return None
    
    # Safely verify password, handling invalid hashes
    try:
        if pwd_context.verify(password, user.hashed_password):
            return user
    except Exception:
        # Hash is invalid or corrupted
        pass
    return None
