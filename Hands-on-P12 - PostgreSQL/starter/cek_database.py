from app.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    hasil = conn.execute(
        text("SELECT to_regclass('public.alembic_version')")
    ).scalar()

    print("Tabel alembic_version:", hasil)