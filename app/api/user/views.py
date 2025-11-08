from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.db import get_db
from app.api.user import crud, schema

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/register")
def register_user(user: schema.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = crud.create_user(db, user)
    return {
        "status": "success",
        "data": [{
            "id": new_user.id,
            "username": new_user.username,
            "email": new_user.email
        }],
        "page": 1,
        "page_size": 1,
        "total": 1,
        "total_pages": 1
    }

@router.post("/login")
def login_user(user: schema.UserLogin, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, user.email)
    if not db_user or not crud.verify_password(user.password, db_user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    return {
        "status": "successs fully login",
        "data": [{
            "id": db_user.id,
            "username": db_user.username,
            "email": db_user.email
        }],
        "page": 1,
        "page_size": 1,
        "total": 1,
        "total_pages": 1
    }
