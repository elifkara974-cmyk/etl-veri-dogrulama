from datetime import date
from typing import Literal
from pydantic import BaseModel, Field


class SiparisKaydi(BaseModel):
    siparis_id: int = Field(gt=0)
    tarih: date
    urun: str = Field(min_length=2)
    adet: int = Field(gt=0)
    birim_fiyat: float = Field(gt=0)
    durum: Literal["Tamamlandi", "Beklemede", "Iptal"]
