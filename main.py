from src.pipeline import calistir_etl

if __name__ == "__main__":
    sonuc = calistir_etl()
    print("ETL tamamlandı! Özet KPI:")
    for anahtar, deger in sonuc.items():
        print(f" - {anahtar}: {deger}")
