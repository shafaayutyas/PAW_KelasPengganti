from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from app.database import get_db
from app import models, schemas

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