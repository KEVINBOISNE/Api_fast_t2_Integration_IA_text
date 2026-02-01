from sqlalchemy import Column, Integer, String, Float
from app.db.database import Base


class ProductModel(Base):
    __tablename__ = 'Products'

    id = Column(Integer, primary_key=True)
    name = Column(String(200))
    price = Column(Float(100))
    # def __repr__(self):
    #     return f"<Book(title='{self.name}', author='{self.id}')>"
