import csv
import json
import sqlite3
from pathlib import Path
from pydantic import ValidationError
from src.validator import SiparisKaydi


def calistir_etl(
    giris_yolu: str = "data/ham_veri.csv",
    db_yolu: str = "output/operasyon.db",
    hata_yolu: str = "output/hatali_satirlar.csv",
    rapor_yolu: str = "output/kpi_raporu.json",
) -> dict:
    Path("output").mkdir(exist_ok=True)
    temiz_kayitlar = []
    hatali_kayitlar = []

    with open(giris_yolu, mode="r", encoding="utf-8-sig") as dosya:
        okuyucu = csv.DictReader(dosya)
        for satir_no, satir in enumerate(okuyucu, start=2):
            try:
                kayit = SiparisKaydi(**satir)
                temiz_kayitlar.append(kayit)
            except ValidationError as hata:
                hatali_kayitlar.append({
                    "satir_no": satir_no,
                    "siparis_id": satir.get("siparis_id", ""),
                    "hata_detayi": "; ".join(
                        [e["msg"] + " (" + ".".join(map(str, e["loc"])) + ")" for e in hata.errors()]
                    ),
                })

    conn = sqlite3.connect(db_yolu)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS siparisler (
            siparis_id INTEGER PRIMARY KEY,
            tarih TEXT,
            urun TEXT,
            adet INTEGER,
            birim_fiyat REAL,
            toplam_tutar REAL,
            durum TEXT
        )
    """)
    for k in temiz_kayitlar:
        toplam = round(k.adet * k.birim_fiyat, 2)
        cur.execute("""
            INSERT OR REPLACE INTO siparisler
            (siparis_id, tarih, urun, adet, birim_fiyat, toplam_tutar, durum)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (k.siparis_id, str(k.tarih), k.urun, k.adet, k.birim_fiyat, toplam, k.durum))
    conn.commit()
    conn.close()

    with open(hata_yolu, mode="w", newline="", encoding="utf-8-sig") as dosya:
        alanlar = ["satir_no", "siparis_id", "hata_detayi"]
        yazici = csv.DictWriter(dosya, fieldnames=alanlar)
        yazici.writeheader()
        yazici.writerows(hatali_kayitlar)

    toplam_ciro = round(
        sum(k.adet * k.birim_fiyat for k in temiz_kayitlar if k.durum == "Tamamlandi"), 2
    )
    rapor = {
        "toplam_islenen_satir": len(temiz_kayitlar) + len(hatali_kayitlar),
        "gecerli_kayit_sayisi": len(temiz_kayitlar),
        "hatali_kayit_sayisi": len(hatali_kayitlar),
        "tamamlanan_toplam_ciro": toplam_ciro,
    }
    with open(rapor_yolu, mode="w", encoding="utf-8-sig") as dosya:
        json.dump(rapor, dosya, ensure_ascii=False, indent=2)

    return rapor

