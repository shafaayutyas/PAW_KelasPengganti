from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from .database import get_db
from .models import Matkul


app = FastAPI(title="API KRS dengan PostgreSQL")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"]
)


# Schema untuk menerima data mata kuliah
class MatkulCreate(BaseModel):
    kode: str = Field(min_length=1, max_length=12)
    nama: str = Field(min_length=1)
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None


# GET /matkul
@app.get("/matkul")
def get_matkul(db: Session = Depends(get_db)):
    hasil = db.execute(
        select(Matkul).order_by(Matkul.id)
    ).scalars().all()

    return [
        {
            "id": m.id,
            "kode": m.kode,
            "nama": m.nama,
            "sks": m.sks,
            "deskripsi": m.deskripsi
        }
        for m in hasil
    ]


# POST /matkul
@app.post("/matkul", status_code=201)
def create_matkul(
    data: MatkulCreate,
    db: Session = Depends(get_db)
):
    # Periksa apakah kode mata kuliah sudah digunakan
    matkul_ada = db.execute(
        select(Matkul).where(Matkul.kode == data.kode)
    ).scalar_one_or_none()

    if matkul_ada:
        raise HTTPException(
            status_code=409,
            detail="Kode mata kuliah sudah terdaftar"
        )

    matkul_baru = Matkul(
        kode=data.kode,
        nama=data.nama,
        sks=data.sks,
        deskripsi=data.deskripsi
    )

    try:
        db.add(matkul_baru)
        db.commit()
        db.refresh(matkul_baru)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Kode mata kuliah sudah terdaftar"
        )

    return {
        "id": matkul_baru.id,
        "kode": matkul_baru.kode,
        "nama": matkul_baru.nama,
        "sks": matkul_baru.sks,
        "deskripsi": matkul_baru.deskripsi
    }