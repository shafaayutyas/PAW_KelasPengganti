
from sqlalchemy import Integer, String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Kategori(Base):
    __tablename__ = "kategori"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nama: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)

    items: Mapped[list["Item"]] = relationship(back_populates="kategori")


class Item(Base):
    __tablename__ = "item"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    kategori_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("kategori.id"), nullable=False
    )
    nama: Mapped[str] = mapped_column(String(150), nullable=False)
    nama_latin: Mapped[str | None] = mapped_column(String(150), nullable=True)
    frekuensi_siram: Mapped[str | None] = mapped_column(String(100), nullable=True)
    kebutuhan_cahaya: Mapped[str | None] = mapped_column(String(30), nullable=True)

    kategori: Mapped["Kategori"] = relationship(back_populates="items")
