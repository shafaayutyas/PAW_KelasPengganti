
from pydantic import BaseModel, ConfigDict, Field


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

class RekomendasiPerawatanIn(BaseModel):
    nama: str = Field(min_length=1, max_length=150)
    nama_latin: str | None = None
    kategori: str = Field(min_length=1, max_length=100)
    frekuensi_siram: str | None = None
    kebutuhan_cahaya: str | None = None


class RekomendasiPerawatanResponse(BaseModel):
    rekomendasi: str = Field(min_length=30, max_length=5000)