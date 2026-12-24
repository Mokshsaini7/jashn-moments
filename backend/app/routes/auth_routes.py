import os
from fastapi import APIRouter, HTTPException
from ..schemas import LoginRequest
from ..auth import create_access_token, _password_hash, verify_password

router = APIRouter(prefix="/api/auth", tags=["authentication"])

@router.post("/login")
def login(payload: LoginRequest):
    username = os.getenv("ADMIN_USERNAME", "admin")
    configured = os.environ["ADMIN_PASSWORD"]
    if payload.username != username or not verify_password(payload.password, _password_hash(configured)):
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    return {"access_token": create_access_token(username), "token_type": "bearer"}
