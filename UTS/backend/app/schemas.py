
from pydantic import BaseModel, ConfigDict


# Schema untuk respons kategori
class KategoriResponse(BaseModel):
    id: int
    nama: str
    deskripsi: str | None = None

    model_config = ConfigDict(from_attributes=True)


# Schema untuk menambahkan tanaman
class ItemCreate(BaseModel):
    kategori_id: int
    nama: str
    nama_latin: str | None = None
    frekuensi_siram: str | None = None
    kebutuhan_cahaya: str | None = None


# Schema untuk memperbarui tanaman
class ItemUpdate(BaseModel):
    kategori_id: int | None = None
    nama: str | None = None
    nama_latin: str | None = None
    frekuensi_siram: str | None = None
    kebutuhan_cahaya: str | None = None


# Schema untuk respons item
class ItemResponse(BaseModel):
    id: int
    kategori_id: int
    nama: str
    nama_latin: str | None = None
    frekuensi_siram: str | None = None
    kebutuhan_cahaya: str | None = None

    model_config = ConfigDict(from_attributes=True)
