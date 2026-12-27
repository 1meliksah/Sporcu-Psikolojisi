import pytest
import pandas as pd
from ss_ped_sistem import PsikolojikDegerlendirmeSistemi

@pytest.fixture
def sistem():
    return PsikolojikDegerlendirmeSistemi()

# TS-01: Düşük Risk Senaryosu (Birim Testi / Kara Kutu)
def test_dusuk_risk_hesaplama(sistem):
    skor = sistem.risk_skoru_hesapla(sakatlik_suresi_gun=15, tekrar_sayisi=1, kaygi_puani=2, motivasyon_kaybi=2, ozguven_eksikligi=2)
    durum, _ = sistem.karar_destek_onerisi(skor)
    assert skor == 19.0
    assert durum == "Düşük Risk"

# TS-02: Orta Risk Senaryosu (Birim Testi / Kara Kutu)
def test_orta_risk_hesaplama(sistem):
    skor = sistem.risk_skoru_hesapla(sakatlik_suresi_gun=60, tekrar_sayisi=2, kaygi_puani=6, motivasyon_kaybi=5, ozguven_eksikligi=5)
    durum, _ = sistem.karar_destek_onerisi(skor)
    assert 35.0 <= skor < 70.0
    assert durum == "Orta Risk"

# TS-03: Yüksek Risk ve Üst Sınır Kısıtlama Testi (Sınır Değer Analizi)
def test_yuksek_risk_ve_maksimum_sinir(sistem):
    skor = sistem.risk_skoru_hesapla(sakatlik_suresi_gun=300, tekrar_sayisi=5, kaygi_puani=10, motivasyon_kaybi=10, ozguven_eksikligi=10)
    durum, oneri = sistem.karar_destek_onerisi(skor)
    assert skor == 100.0
    assert durum == "Yüksek Risk"
    assert "ACİL MÜDAHALE" in oneri

# TS-04: Kritik Eşik Geçiş Testi (Beyaz Kutu Testi - 35 ve 70 Sınırları)
def test_esik_deger_gecisleri(sistem):
    assert sistem.karar_destek_onerisi(34.99)[0] == "Düşük Risk"
    assert sistem.karar_destek_onerisi(35.00)[0] == "Orta Risk"
    assert sistem.karar_destek_onerisi(69.99)[0] == "Orta Risk"
    assert sistem.karar_destek_onerisi(70.00)[0] == "Yüksek Risk"

# TS-05: Hatalı Girdi ve İstisna Yönetimi Testi (Negatif Değer / Aralık Dışı Ölçek)
def test_hatali_girdi_istisnasi(sistem):
    with pytest.raises(ValueError):
        sistem.risk_skoru_hesapla(-10, 1, 5, 5, 5)
    with pytest.raises(ValueError):
        sistem.risk_skoru_hesapla(30, 1, 12, 5, 5)

# TS-06: Toplu Veri Seti Entegrasyon Testi (Entegrasyon Testi)
def test_toplu_veri_entegrasyonu(sistem):
    df = pd.DataFrame([
        {"Sporcu_ID": "T1", "Sure_Gun": 20, "Tekrar": 1, "Kaygi": 2, "Motivasyon_Kaybi": 2, "Ozguven_Eksikligi": 2},
        {"Sporcu_ID": "T2", "Sure_Gun": 180, "Tekrar": 3, "Kaygi": 9, "Motivasyon_Kaybi": 9, "Ozguven_Eksikligi": 9}
    ])
    sonuc = sistem.toplu_analiz(df)
    assert len(sonuc) == 2
    assert list(sonuc["Risk_Durumu"]) == ["Düşük Risk", "Yüksek Risk"]
