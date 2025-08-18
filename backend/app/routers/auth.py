
import os, datetime
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from jose import jwt
from passlib.context import CryptContext
from app.db import get_db
from app import models, schemas

router = APIRouter()
pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")
SECRET = os.getenv("JWT_SECRET", "change_me")
EXPIRE = int(os.getenv("JWT_EXPIRE_MINUTES", "43200"))  # 30 giorni
ALGO = "HS256"

def create_token(sub: str, role: str):
    payload = {"sub": sub, "role": role, "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=EXPIRE)}
    return jwt.encode(payload, SECRET, algorithm=ALGO)

@router.post("/login", response_model=schemas.TokenOut)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == form.username).first()
    if not user or not pwd.verify(form.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return {"access_token": create_token(user.email, user.role)}

@router.post("/signup", response_model=schemas.UserOut)
def signup(data: schemas.UserCreate, db: Session = Depends(get_db)):
    if db.query(models.User).filter(models.User.email == data.email).first():
        raise HTTPException(400, "Email already exists")
    user = models.User(email=data.email, name=data.name, role=data.role, password_hash=pwd.hash(data.password))
    db.add(user); db.commit(); db.refresh(user)
    return {"id": user.id, "email": user.email, "name": user.name, "role": user.role}
