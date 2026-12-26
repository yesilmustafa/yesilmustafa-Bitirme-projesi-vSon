# Halka Arz Fiyat Boşluklarının Makine Öğrenmesi Yöntemleriyle Tahmini

Bu depo, Ahmet Yesevi Üniversitesi Bilgisayar Mühendisliği Tezsiz Yüksek Lisans dönem projesi kapsamında hazırlanan
"Halka Arz Fiyat Boşluklarının Makine Öğrenmesi Yöntemleriyle Tahmini" çalışmasının veri setini, analiz kodunu ve çıktılarını içerir. Rapordaki Tablo 4.2–4.19 ve Şekil 4.1–4.2 bu depodaki kodla üretilmiştir.

- **Hazırlayan:** Mustafa YEŞİL
- **Danışman:** Doç. Dr. Mete ÇELİK
- **Yıl:** 2026

## Çalışmanın özeti

Borsa İstanbul'da (BİST) 04.01.2023–17.09.2026 döneminde ilk kez işlem gören 143 pay halka arzından yatırım ortaklıkları
çıkarılarak oluşturulan 125 halka arzlık örneklemde ilk gün getirisi tahmin edilmiştir. İki görev ele alınmıştır:

1. **Regresyon:** İlk gün getirisi (%) = (P1 − P0) / P0 × 100
2. **Sınıflandırma:** İlk gün tavan kapanış (getiri ≥ %9,5 ise 1, değilse 0)

Karşılaştırılan modeller: naif temel modeller (ortalama / çoğunluk sınıfı), OLS, lojistik regresyon, rastgele orman (RF),
XGBoost, LightGBM, yapay sinir ağı (MLP) ve SVM/SVR. Modeller açıklanabilir yapay zekâ yöntemleri SHAP ve LIME ile yorumlanmıştır.

## Deney tasarımı

| Adım | Açıklama |
|---|---|
| Sıralama | Halka arzlar ilk işlem tarihine göre sıralanmıştır. |
| Eğitim kümesi | İlk 106 halka arz (04.01.2023–22.05.2026) |
| Test kümesi | Son 19 halka arz (01.07.2026–17.09.2026), yalnızca bir kez kullanılmıştır. |
| Model seçimi | Eğitim kümesinde üç katlı genişleyen pencereli zaman sıralı çapraz doğrulama (TimeSeriesSplit, n_splits = 3, test_size = 18) ve ızgara araması |
| Ön işleme | Eksik değer doldurma (medyan) ve standartlaştırma, her katta yalnızca eğitim verisinden öğrenilir (scikit-learn Pipeline). |
| Değerlendirme | Regresyon: RMSE, MAE, R². Sınıflandırma: AUC-ROC, F1, doğruluk. |
| Anlamlılık testleri | HLN düzeltmeli Diebold-Mariano testi ve Wilcoxon işaretli sıra testi |
| Açıklanabilirlik | TreeSHAP (RF, test kümesi) ve üç halka arz için LIME; tutarlılık Spearman sıra korelasyonu ile ölçülmüştür. |
| Ek deneyler | Hiperparametre duyarlılığı (eğitim kümesinde çapraz doğrulama) ve 60/40, 80/20 eğitim-test oranları |
| Tohum değeri | Tüm rastgele süreçlerde 42 |

## Veri kaynakları

Tüm veriler kamuya açık kaynaklardan derlenmiştir:

| Veri | Kaynak |
|---|---|
| Halka arz fiyatı, büyüklüğü, katılımcı sayısı, iskonto, pazar, dağıtım yöntemi, aracı kurum, sektör | ArzTakip, Borsa.Doviz.com (https://borsa.doviz.com/halka-arz/gecmis-halka-arzlar) |
| Doğrulama | Kamuyu Aydınlatma Platformu (https://www.kap.org.tr) |
| BIST 100 (XU100.IS) ve USD/TRY (USDTRY=X) günlük serileri | Yahoo Finance, `yfinance` kütüphanesi |
| Politika faizi (bir hafta vadeli repo) | Türkiye Cumhuriyet Merkez Bankası (https://www.tcmb.gov.tr) |

> **Not:** Ticari sitelerden ve Yahoo Finance'ten alınan verilerin yeniden dağıtımı ilgili sitelerin kullanım koşullarına tabidir.
> `veri/ipo_dataset.csv` araştırmacı tarafından bu kaynaklardan derlenmiş ve türetilmiş değişkenleri içerir; ham fiyat serileri paylaşılmamıştır.

Değişkenlerin tanımı için `veri/VERI_SOZLUGU.md` dosyasına bakınız.

## Temel bulgular

| Görev | Seçilen model (CV ölçütü) | Test sonucu | Temel modele göre anlamlılık |
|---|---|---|---|
| Regresyon | Rastgele orman (CV RMSE = 4,407) | R² = −0,099 | Naif ortalamaya göre DM p = 0,698 |
| Sınıflandırma | Lojistik regresyon (CV AUC = 0,786) | AUC = 0,821; doğruluk = 0,737 | Çoğunluk sınıfına göre DM p = 0,285 |

Hiçbir model çiftinde 0,05 düzeyinde anlamlı fark bulunmamıştır. SHAP analizinde önceki 30 gündeki halka arz sayısı (%46,0) ve
katılımcı sayısı (%21,3) en önemli değişkenlerdir. Ayrıntılar `sonuclar/tablolar/` klasöründedir.

## Klasör yapısı

```
Bitirme-projesi-vSon/
├── README.md
├── requirements.txt
├── veri/
│   ├── VERI_SOZLUGU.md                     sütun tanımları
│   ├── ipo_dataset.csv                     143 halka arz (model_orneklemi = 1 olan 125 satır modellemede kullanılır)
│   ├── bist_ipo_veri.csv                   kodun girdisi (125 halka arz; hazirla_veri.py ile üretilir)
│   ├── tum_pay_arzlari.csv                 143 pay halka arzının kod ve tarih listesi (hazirla_veri.py ile üretilir)
│   └── yahoo_capraz_kontrol_2023_2025.csv  77 halka arzda ilk gün getirisinin Yahoo Finance ile karşılaştırılması
├── kod/
│   ├── config.py           sabitler: 106/19 bölme, TimeSeriesSplit(3, 18), tavan eşiği %9,5, tohum 42
│   ├── hazirla_veri.py     ipo_dataset.csv → bist_ipo_veri.csv ve tum_pay_arzlari.csv
│   ├── data_prep.py        hedefler, log dönüşümleri, önceki 30 gün arz sayısı, kukla değişkenler, zaman sıralı bölme
│   ├── models.py           işlem hatları ve hiperparametre ızgaraları (Tablo 4.2)
│   ├── evaluation.py       ölçütler, HLN düzeltmeli Diebold-Mariano ve Wilcoxon testleri
│   ├── experiment.py       Deney 1 çekirdeği
│   ├── xai_analysis.py     TreeSHAP ve LIME
│   ├── run_eda.py          Tablo 4.3–4.5, Şekil 4.1
│   ├── run_deney1.py       Tablo 4.2, 4.6–4.9 ve tüm model çiftleri için testler
│   ├── run_deney2.py       Tablo 4.18, Şekil 4.2
│   ├── run_deney3.py       Tablo 4.19
│   ├── ek_deneyler.py      Tablo 4.10–4.17: hiperparametre duyarlılığı ve farklı eğitim-test oranları
│   ├── main.py             tüm analizi sırayla çalıştırır
│   └── notebooks/          aynı adımları çağıran jupytext defterleri
└── sonuclar/
    ├── tablolar/           kodun ürettiği tablolar (CSV)
    ├── sekiller/           Şekil 4.1 ve 4.2
    └── calistirma_kaydi.txt   main.py çalıştırmasının ekran çıktısı
```

## Çalıştırma

```bash
pip install -r requirements.txt
python kod/hazirla_veri.py
python kod/main.py
python kod/ek_deneyler.py
```

Analizin tamamı iki çekirdekli bir bilgisayarda yaklaşık 3–4 dakika sürer. Defterleri açmak için:
`jupytext --to ipynb kod/notebooks/*.py`

## Not

Analiz kodunun hazırlanmasında üretken yapay zekâ aracından yararlanılmış; kod araştırmacı tarafından bu depodaki veriyle
çalıştırılmış, hataları ayıklanmış ve çıktıları denetlenmiştir.

## Atıf

Yeşil, M. (2026). *Halka arz fiyat boşluklarının makine öğrenmesi yöntemleriyle tahmini* (Tezsiz yüksek lisans dönem projesi).
Ahmet Yesevi Üniversitesi, Bilgisayar Mühendisliği.
