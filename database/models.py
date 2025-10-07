from database.db import Base
from sqlalchemy import Column, Integer, String


class TestModel(Base):
    __tablename__ = "test"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=True)
