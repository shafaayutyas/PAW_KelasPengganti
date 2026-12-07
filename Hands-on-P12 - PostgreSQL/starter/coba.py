from sqlalchemy import select
from app.database import Session, engine
from app.models import Matkul

with Session(engine) as db:
    stmt = (
        select(Matkul)
        .where(Matkul.sks == 3)
        .order_by(Matkul.nama)
    )

    hasil = db.scalars(stmt).all()

    for matkul in hasil:
        print(matkul.kode, matkul.nama, matkul.sks)