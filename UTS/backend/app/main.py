import os
import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from app.database import get_db
from app import models, schemas

load_dotenv()

app = FastAPI(
    title="API Koleksi Tanaman Hias",
    description="API untuk mengelola koleksi tanaman hias",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/kategori", response_model=list[schemas.KategoriResponse])
def get_kategori(db: Session = Depends(get_db)):
    kategori = db.query(models.Kategori).all()
    return kategori

@app.get("/items", response_model=list[schemas.ItemResponse])
def get_items(db: Session = Depends(get_db)):
    items = db.query(models.Item).all()
    return items

@app.get("/items/{item_id}", response_model=schemas.ItemResponse)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Item tidak ditemukan"
        )

    return item

@app.post(
    "/items",
    response_model=schemas.ItemResponse,
    status_code=status.HTTP_201_CREATED
)
def create_item(data: schemas.ItemCreate, db: Session = Depends(get_db)):
    kategori = db.query(models.Kategori).filter(
        models.Kategori.id == data.kategori_id
    ).first()

    if kategori is None:
        raise HTTPException(
            status_code=404,
            detail="Kategori tidak ditemukan"
        )

    item_baru = models.Item(**data.model_dump())

    db.add(item_baru)
    db.commit()
    db.refresh(item_baru)

    return item_baru

@app.put("/items/{item_id}", response_model=schemas.ItemResponse)
def update_item(
    item_id: int,
    data: schemas.ItemUpdate,
    db: Session = Depends(get_db)
):
    item = db.query(models.Item).filter(
        models.Item.id == item_id
    ).first()

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Item tidak ditemukan"
        )

    update_data = data.model_dump(exclude_unset=True)

    if "kategori_id" in update_data:
        kategori = db.query(models.Kategori).filter(
            models.Kategori.id == update_data["kategori_id"]
        ).first()

        if kategori is None:
            raise HTTPException(
                status_code=404,
                detail="Kategori tidak ditemukan"
            )

    for key, value in update_data.items():
        setattr(item, key, value)

    db.commit()
    db.refresh(item)

    return item

@app.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(
        models.Item.id == item_id
    ).first()

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Item tidak ditemukan"
        )

    db.delete(item)
    db.commit()

    return {
        "message": "Item berhasil dihapus"
    }


@app.post(
    "/rekomendasi-perawatan",
    response_model=schemas.RekomendasiPerawatanResponse
)
async def rekomendasi_perawatan(
    data: schemas.RekomendasiPerawatanIn
):
    mode = os.getenv("AI_MODE", "mock").lower()

    # Mode simulasi untuk pengujian tanpa API key
    if mode == "mock":
        rekomendasi = f"""
Panduan Perawatan {data.nama}

1. Penempatan:
Letakkan tanaman di tempat yang sesuai dengan karakteristik
dan kebutuhan lingkungannya. Pastikan sirkulasi udara baik.

2. Pencahayaan:
Sesuaikan paparan cahaya dengan kebutuhan tanaman,
yaitu {data.kebutuhan_cahaya or 'kebutuhan cahaya yang sesuai'}.

3. Penyiraman:
Perhatikan kondisi media tanam sebelum menyiram.
Informasi frekuensi penyiraman yang tercatat:
{data.frekuensi_siram or 'Belum tersedia'}.

4. Pemupukan:
Gunakan pupuk sesuai kebutuhan dan petunjuk dosis produk.
Hindari pemupukan berlebihan.

5. Perawatan tambahan:
Periksa kondisi daun dan batang secara berkala.
Bersihkan daun dari debu serta periksa tanda-tanda hama
atau penyakit.
"""
        return {"rekomendasi": rekomendasi.strip()}

    # Mode Gemini API
    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("AI_MODEL", "gemini-2.5-flash-lite")

    if not api_key:
        raise HTTPException(
            status_code=503,
            detail="GEMINI_API_KEY belum dikonfigurasi."
        )

    sistem = """
Kamu adalah asisten ahli perawatan tanaman hias.

Buat panduan perawatan berdasarkan informasi tanaman yang diberikan.
Bahas secara terperinci:
1. Penempatan indoor atau outdoor.
2. Kebutuhan pencahayaan.
3. Penyiraman.
4. Pemupukan.
5. Kelembapan dan sirkulasi udara.
6. Pemangkasan.
7. Pengendalian hama dan penyakit.

Berikan saran yang spesifik sesuai karakteristik tanaman.
Jangan mengarang informasi yang tidak diketahui.
Jika informasi kurang, berikan saran umum dan jelaskan bahwa
perawatan perlu disesuaikan dengan kondisi tanaman.

Kembalikan hasil dalam JSON valid dengan format:
{"rekomendasi": "isi panduan perawatan tanaman"}
"""

    informasi = f"""
Nama tanaman: {data.nama}
Nama latin: {data.nama_latin or 'Tidak tersedia'}
Kategori: {data.kategori}
Frekuensi penyiraman: {data.frekuensi_siram or 'Tidak tersedia'}
Kebutuhan cahaya: {data.kebutuhan_cahaya or 'Tidak tersedia'}
"""

    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                headers={
                    "x-goog-api-key": api_key,
                    "Content-Type": "application/json",
                },
                json={
                    "contents": [
                        {
                            "parts": [
                                {
                                    "text": sistem + "\n\n" + informasi
                                }
                            ]
                        }
                    ],
                    "generationConfig": {
                        "responseMimeType": "application/json",
                        "temperature": 0.4,
                    },
                },
            )

            response.raise_for_status()

            hasil_api = response.json()
            isi = hasil_api["candidates"][0]["content"]["parts"][0]["text"]

            hasil = schemas.RekomendasiPerawatanResponse.model_validate_json(
                isi
            )

            return hasil

    except httpx.HTTPStatusError as e:
        print("Gemini HTTP status:", e.response.status_code)
        print("Gemini response:", e.response.text)

        raise HTTPException(
            status_code=502,
            detail="Layanan Gemini menolak atau gagal memproses permintaan."
        )

    except (httpx.HTTPError, KeyError, IndexError, TypeError, ValueError):
        raise HTTPException(
            status_code=502,
            detail="Gagal memperoleh rekomendasi dari Gemini AI."
        )
