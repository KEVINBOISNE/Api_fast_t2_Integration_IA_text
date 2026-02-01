from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.db.database import SessionLocal
from app.models.users import User as UserModel
from app.schemas.users import User as UserSchema, UserCreate, Token, UserLogin
from app.dependencies.auth import get_current_user
from app.dependencies import auth

router = APIRouter(prefix="/users", tags=["users"])
routerAuth = APIRouter(prefix="", tags=["auth"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_user_by_email_from_db(db: Session, email: str):
    return db.query(UserModel).filter(UserModel.email == email).first()


def create_user(db: Session, user: UserCreate):
    hashed_pwd = auth.hash_password(user.password)
    db_user = UserModel(
        email=user.email,
        nom=user.nom,
        prenom=user.prenom,
        password=hashed_pwd,
        role="user"
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@router.get("/", response_model=List[UserSchema])
def get_users(db: Session = Depends(get_db)):
    return db.query(UserModel).all()


# @router.get("/{email}", response_model=UserSchema)
# def get_user_by_email(email: str, db: Session = Depends (get_db), current_user = Depends(get_current_user)):
#     user = get_user_by_email_from_db(db, email, current_user)
#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")
#     return user

@router.get("/{email}", response_model=UserSchema, )
def get_user_by_email(email: str, db: Session = Depends (get_db)):
    user = get_user_by_email_from_db(db, email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/register", response_model=UserSchema)
def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = get_user_by_email_from_db(db=db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return create_user(db=db, user=user)


@router.post("/login", response_model=Token)
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    user = get_user_by_email_from_db(db=db, email=user_data.email)
    if not user or not auth.verify_password(user_data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = auth.create_access_token(data={"sub": user.email, "role": user.role})
    return {"access_token": access_token, "token_type": "bearer"}