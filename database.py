import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()


DB_URL = os.getenv(
    "DB_URL", "mysql+pymysql://root:Ngmai2804@localhost/account_db"
)

SECRET_KEY = os.getenv("SECRET_KEY", "super-secret-key-of-emart-platform")
ALGORITHM = os.getenv("ALGORITHM", "HS256")

Base = declarative_base()

engine = create_engine(DB_URL)

LocalSession = sessionmaker(
    bind=engine, autoflush=False, expire_on_commit=False
)


def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()