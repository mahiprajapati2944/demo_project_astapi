# from sqlalchemy import Column, String
# from sqlalchemy.orm import declarative_base
#
# Base = declarative_base()
#
# class User(Base):
#     __tablename__ = "users"
#     id = Column(String, primary_key=True)
#     email = Column(String, unique=True, nullable=False)
#     hashed_password = Column(String, nullable=False)
#
# async def get_user_db(session):
#     # return session wrapper for FastAPI Users
#     yield session


#--------------------------------------------------
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import declarative_base

DATABASE_URL = "sqlite+aiosqlite:///./test.db"

engine = create_async_engine(DATABASE_URL)

Base = declarative_base()
