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

    # NOMOR 3: Menambahkan mata kuliah
    print("\n=== NOMOR 3 ===")

    kode = "IF25-22030"

    matkul = db.scalar(
        select(Matkul).where(Matkul.kode == kode)
    )

    if matkul is None:
        matkul = Matkul(
            kode=kode,
            nama="Pemrograman Python",
            sks=3
        )
        db.add(matkul)
        db.commit()
        print("Data berhasil ditambahkan.")
    else:
        print("Data sudah tersedia.")

    print(matkul.kode, matkul.nama, matkul.sks)