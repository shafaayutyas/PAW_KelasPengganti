
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Membaca konfigurasi dari file .env
load_dotenv()

# Membuat koneksi ke PostgreSQL
engine = create_engine(os.environ["DATABASE_URL"])

# Base untuk semua model database
class Base(DeclarativeBase):
    pass

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()