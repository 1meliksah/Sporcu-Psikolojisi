# Sakatlık Sonrası Psikolojik Etki Değerlendirme ve Karar Destek Sistemi (SS-PED)

Bu depo, Marmara Üniversitesi **Araştırma Yöntem ve Teknikleri** dersi final projesi kapsamında geliştirilen **Sakatlık Sonrası Psikolojik Etki Değerlendirme ve Karar Destek Sistemi (SS-PED)** yazılımının kaynak kodlarını, otomatik yazılım testlerini, UML diyagramlarını ve analiz çıktılarını içermektedir.

## 1. Proje Özeti
Sporcuların yaşadıkları fiziksel sakatlıkların ardından ortaya çıkan kaygı, motivasyon kaybı ve özgüven eksikliği gibi psikolojik faktörleri nicel verilere dönüştüren; antrenör ve spor psikologlarına sahaya dönüş (Return-to-Sport) kararlarında veri odaklı rehberlik sağlayan Python tabanlı karar destek sistemidir.

## 2. Depo Yapısı
* `ss_ped_sistem.py`: Girdi doğrulama, fiziksel/psikolojik yük hesaplama, risk skorlama ve karar destek önerisi üreten ana yazılım modülü.
* `test_ss_ped.py`: `PyTest` kütüphanesi kullanılarak yazılmış 6 adet otomatik yazılım testi (Birim, Sınır Değer Analizi, Kara Kutu, Beyaz Kutu, İstisna Yönetimi ve Entegrasyon testleri).
* `SS_PED_Final.ipynb`: 20 sporculuk örnek veri seti simülasyonu, istatistiksel analiz ve test çalıştırma adımlarını içeren Google Colab not defteri.
* `ss_ped_analiz_grafik.png`: Simülasyon sonuçlarını gösteren örnek analiz grafiği.
* `use_case_diagram.png`, `class_diagram.png`, `activity_diagram.png`: Güncellenmiş sistem mimarisi UML diyagramları.

## 3. Kullanılan Kütüphaneler
* Python 3.10+
* `pandas`
* `numpy`
* `matplotlib`
* `pytest`

## 4. Kurulum ve Çalıştırma Talimatları
Projeyi yerel bilgisayarınızda çalıştırmak için:

```bash
# Depoyu klonlayın
git clone [https://github.com/1meliksah/Sporcu-Psikolojisi.git](https://github.com/1meliksah/Sporcu-Psikolojisi.git)
cd Sporcu-Psikolojisi

# Gerekli kütüphaneleri kurun
pip install pandas numpy matplotlib pytest

# Otomatik yazılım testlerini çalıştırın
pytest -v test_ss_ped.py
