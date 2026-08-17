from sqlalchemy import Column, String, Integer
from database import Base


class UserModel(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    full_name = Column(String(50), nullable=False)
    hash_password = Column(String(100), nullable=False)
    