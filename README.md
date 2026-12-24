# ETL Veri Dogrulama ve KPI Hatti

Ham CSV siparis verilerini Pydantic ile dogrulayan, hatali satirlari ayri rapora ayiklayan, temiz kayitlari SQLite veritabaniina yazan ve ozet KPI JSON ciktisi ureten Python ETL hatti.

## Kurulum ve Calistirma
```bash
py -m pip install -r requirements.txt
py main.py
py -m pytest

