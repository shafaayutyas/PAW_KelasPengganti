from app.database import engine
from sqlalchemy import text

with engine.connect() as conn:
    hasil = conn.execute(text("""
        SELECT column_name, data_type, is_nullable
        FROM information_schema.columns
        WHERE table_name = 'matkul'
        ORDER BY ordinal_position;
    """))

    for row in hasil:
        print(row)