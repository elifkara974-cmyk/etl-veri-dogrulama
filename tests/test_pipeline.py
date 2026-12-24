from src.pipeline import calistir_etl


def test_etl_hatalari_ayiklar_ve_kpi_uretir():
    sonuc = calistir_etl()
    assert sonuc["toplam_islenen_satir"] == 6
    assert sonuc["gecerli_kayit_sayisi"] == 3
    assert sonuc["hatali_kayit_sayisi"] == 3
    assert sonuc["tamamlanan_toplam_ciro"] > 0
