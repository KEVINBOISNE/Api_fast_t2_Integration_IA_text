from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

from app.db.database import engine, Base, get_db
from app.dependencies import auth
from app.schemas.users import User, UserCreate, UserLogin, Token
from app.routers import ai, products, users as users_service 
Base.metadata.create_all(bind=engine)

app = FastAPI(title="API PRODUCTS")


app.include_router(products.router)
app.include_router(users_service.router)
app.include_router(ai.router)


@app.get("/")
def root():
    return {"message": "Bienvenue sur l'API Products"}




# @app.post("/ai", response_model=ai)
# def register(user: UserCreate, db: Session = Depends(get_db)):
#     db_user = users_service.get_user_by_email_from_db(db=db, email=user.email)
#     if db_user:
#         raise HTTPException(status_code=400, detail="Email already registered")
#     return users_service.create_user(db=db, user=user)
