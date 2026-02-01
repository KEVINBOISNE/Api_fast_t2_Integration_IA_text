from sqlalchemy import Column, Integer, String
from app.db.database import Base

class Ai(Base):
    __tablename__ = "ai"

    id = Column(Integer, primary_key=True, index=True)
    prompt = Column(String)
    
