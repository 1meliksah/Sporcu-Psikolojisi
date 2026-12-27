import pandas as pd
import numpy as np

class PsikolojikDegerlendirmeSistemi:
    """
    Sakatlık Sonrası Psikolojik Etki Değerlendirme ve Karar Destek Sistemi (SS-PED)
    """
    def __init__(self, dusuk_esik=35.0, yuksek_esik=70.0):
        self.dusuk_esik = dusuk_esik
        self.yuksek_esik = yuksek_esik

    def girdi_dogrula(self, sakatlik_suresi_gun, tekrar_sayisi, kaygi_puani, motivasyon_kaybi, ozguven_eksikligi):
        if sakatlik_suresi_gun < 0 or tekrar_sayisi < 0:
            raise ValueError("Sakatlık süresi ve tekrar sayısı negatif olamaz.")
        for puan in [kaygi_puani, motivasyon_kaybi, ozguven_eksikligi]:
            if not (1 <= puan <= 10):
                raise ValueError("Psikolojik ölçek puanları 1 ile 10 arasında olmalıdır.")
        return True

    def fiziksel_yuk_hesapla(self, sakatlik_suresi_gun, tekrar_sayisi):
        sure_puani = min((sakatlik_suresi_gun / 180.0) * 20.0, 20.0)
        tekrar_puani = min(tekrar_sayisi * 3.33, 10.0)
        return round(sure_puani + tekrar_puani, 2)

    def psikolojik_yuk_hesapla(self, kaygi_puani, motivasyon_kaybi, ozguven_eksikligi):
        skor = (kaygi_puani * 2.5) + (motivasyon_kaybi * 2.5) + (ozguven_eksikligi * 2.0)
        return round(skor, 2)

    def risk_skoru_hesapla(self, sakatlik_suresi_gun, tekrar_sayisi, kaygi_puani, motivasyon_kaybi, ozguven_eksikligi):
        self.girdi_dogrula(sakatlik_suresi_gun, tekrar_sayisi, kaygi_puani, motivasyon_kaybi, ozguven_eksikligi)
        fiziksel = self.fiziksel_yuk_hesapla(sakatlik_suresi_gun, tekrar_sayisi)
        psikolojik = self.psikolojik_yuk_hesapla(kaygi_puani, motivasyon_kaybi, ozguven_eksikligi)
        return round(min(fiziksel + psikolojik, 100.0), 2)

    def karar_destek_onerisi(self, skor):
        if skor < 0 or skor > 100:
            raise ValueError("Risk skoru 0-100 aralığında olmalıdır.")
        if skor < self.dusuk_esik:
            return "Düşük Risk", "Standart rehabilitasyon ve takım içi motivasyon desteği yeterlidir."
        elif skor < self.yuksek_esik:
            return "Orta Risk", "Antrenör gözetiminde kademeli dönüş ve haftalık psikolojik takip önerilir."
        else:
            return "Yüksek Risk", "ACİL MÜDAHALE: Uzman spor psikoloğu ile birebir terapi ve sahaya dönüş ertelemesi önerilir."

    def toplu_analiz(self, df):
        sonuc_df = df.copy()
        sonuc_df["Fiziksel_Yuk"] = sonuc_df.apply(
            lambda r: self.fiziksel_yuk_hesapla(r["Sure_Gun"], r["Tekrar"]), axis=1
        )
        sonuc_df["Psikolojik_Yuk"] = sonuc_df.apply(
            lambda r: self.psikolojik_yuk_hesapla(r["Kaygi"], r["Motivasyon_Kaybi"], r["Ozguven_Eksikligi"]), axis=1
        )
        sonuc_df["Risk_Skoru"] = sonuc_df.apply(
            lambda r: self.risk_skoru_hesapla(r["Sure_Gun"], r["Tekrar"], r["Kaygi"], r["Motivasyon_Kaybi"], r["Ozguven_Eksikligi"]), axis=1
        )
        kararlar = sonuc_df["Risk_Skoru"].apply(self.karar_destek_onerisi)
        sonuc_df["Risk_Durumu"] = [k[0] for k in kararlar]
        sonuc_df["Sistem_Onerisi"] = [k[1] for k in kararlar]
        return sonuc_df
