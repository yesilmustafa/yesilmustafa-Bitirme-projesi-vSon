# Veri Sözlüğü (`ipo_dataset.csv`)

- **Kapsam:** 04.01.2023 – 17.09.2026 tarihleri arasında Borsa İstanbul'da (BIST) ilk kez işlem gören tamamlanmış pay halka arzları (**N = 143**).
- **Modelleme Örneklemi (`model_orneklemi = 1`):** Yatırım ortaklıkları (17 GYO, 1 GSYO; toplam 18 ihraççı) hariç tutulduktan sonra kalan **n = 125** halka arz.
- **Veri Sızıntısı İlkesi:** Modellemeye giren 16 bağımsız değişkenin tamamı ilk işlem gününden (`ilk_islem_tarihi`) önce kesinleşen bilgilerden türetilmiştir. Listeleme sonrası oluşan alanlar (`bist_endeksler`, `katilim_endeksine_uygun`, `tavan_serisi`) model matrisine alınmamıştır.
- **Kaynak Katmanı ve Sınırlılık:** Halka arz işlem verileri ArzTakip (KAP ve BIST duyuruları derlemesi) üzerinden toplanmış, fiyat ve arz büyüklüğü Borsa.Doviz ile çapraz doğrulanmış (143 ihraççıda %2 üzeri sapma sayısı = 0), seçili hisseler Yahoo Finance ile kontrol edilmiştir. Piyasa değişkenleri doğrudan Yahoo Finance (`XU100.IS`, `USDTRY=X`) ve TCMB (`tcmb.gov.tr`, 1 hafta vadeli repo faizi) kaynaklarından alınmıştır. `sermaye_artirimi_payi`, `ortak_satisi_payi` ve `asiri_talep_orani` yapısal kaynaklarda yer almadığından uydurulmamış, eksik (`NaN`) bırakılmıştır.

## Sütun Tanımları

| Sütun Adı | Tür | Açıklama / Ölçüm | Eksiklik (n=125) | Kaynak |
| :--- | :--- | :--- | :---: | :--- |
| `islem_kodu` | Metin | BIST işlem kodu (GLRYH kaydı A1CAP olarak düzeltildi) | 0 (%0,0) | ArzTakip / Borsa.Doviz |
| `sirket_adi` | Metin | İhraççı şirketin tam unvanı | 0 (%0,0) | ArzTakip / KAP |
| `ilk_islem_tarihi` | Tarih | Payların BIST'te ilk kez işlem gördüğü tarih (YYYY-AA-GG) | 0 (%0,0) | ArzTakip / Borsa.Doviz |
| `yil` | Tamsayı | İlk işlem yılı (2023–2026) | 0 (%0,0) | Türetilmiş |
| `pazar` | Kategorik | BIST işlem pazarı (Yıldız Pazar / Ana Pazar) | 0 (%0,0) | ArzTakip / BIST |
| `sektor` | Kategorik | Ana faaliyet sektörü (6 grup: Üretim, Gıda, Teknoloji, Enerji, Finans, Hizmet ve Diğer) | 0 (%0,0) | ArzTakip / KAP |
| `yatirim_ortakligi` | İkili (0/1) | GYO/GSYO/YO göstergesi (1 = dışlanan yatırım ortaklığı) | 0 (%0,0) | Şirket unvanı / BIST |
| `model_orneklemi` | İkili (0/1) | Ana ML modelleme örneklemine dahil (1 = dahil, n=125) | 0 (%0,0) | Türetilmiş |
| `halka_arz_fiyati` | Sürekli (TL) | Pay başına halka arz satış fiyatı (P0) | 0 (%0,0) | ArzTakip / Borsa.Doviz |
| `satilan_pay_adedi` | Tamsayı | Halka arzda satılan toplam nominal pay (lot) adedi | 0 (%0,0) | ArzTakip / KAP |
| `halka_arz_buyuklugu_tl` | Sürekli (TL) | Halka arz büyüklüğü = halka_arz_fiyati × satilan_pay_adedi (şirket hasılatı değil) | 0 (%0,0) | Hesaplanan / Doğrulanan |
| `dagitim_yontemi` | Kategorik | Satış/dağıtım yöntemi (Eşit Dağıtım / Oransal Dağıtım) | 0 (%0,0) | ArzTakip / KAP |
| `iskonto_orani` | Sürekli (%) | Fiyat tespit raporundaki halka arz iskontosu (%) | 12 (%9,6) | ArzTakip / KAP |
| `araci_kurum` | Metin | Konsorsiyum lideri aracı kurum (EBEBK: Ünlü Menkul) | 0 (%0,0) | ArzTakip / Ünlü & Co |
| `katilimci_sayisi` | Tamsayı | Dağıtım sonucunda pay alan toplam yatırımcı sayısı (ilk işlem öncesi KAP) | 0 (%0,0) | ArzTakip / Borsa.Doviz |
| `bireysel_katilimci_sayisi` | Tamsayı | Yurt içi bireysel katılımcı sayısı | 0 (%0,0) | ArzTakip / KAP |
| `bireysel_tahsisat_orani` | Sürekli (%) | Yurt içi bireysel yatırımcılara ayrılan tahsisat oranı (%) | 32 (%25,6) | ArzTakip / KAP |
| `sermaye_artirimi_payi` | Sürekli (%) | Sermaye artırımı yoluyla satılan pay oranı (toplanamadı, NaN) | 125 (%100,0) | KAP izahname (eksik) |
| `ortak_satisi_payi` | Sürekli (%) | Ortak satışı yoluyla satılan pay oranı (toplanamadı, NaN) | 125 (%100,0) | KAP izahname (eksik) |
| `asiri_talep_orani` | Sürekli (kat) | Toplam talebin arz tutarına oranı (toplanamadı, NaN) | 125 (%100,0) | KAP sonuç bildirimi (eksik) |
| `ilk_gun_kapanis` | Sürekli (TL) | İlk işlem günü düzeltilmemiş kapanış fiyatı (P1) | 0 (%0,0) | ArzTakip / BIST / YF |
| `ilk_gun_getiri` | Sürekli (%) | Regresyon hedefi: (P1 − P0) / P0 × 100 | 0 (%0,0) | Hesaplanan |
| `ilk_gun_tavan` | İkili (0/1) | Sınıflandırma hedefi: 1 eğer ilk_gun_getiri ≥ %9,5; aksi halde 0 | 0 (%0,0) | Hesaplanan |
| `bist100_30g_getiri` | Sürekli (%) | İlk işlem gününden önceki 30 takvim günü BIST 100 getirisi | 0 (%0,0) | Yahoo Finance (XU100.IS) |
| `usdtry_30g_degisim` | Sürekli (%) | İlk işlem gününden önceki 30 takvim günü USD/TRY değişimi | 0 (%0,0) | Yahoo Finance (USDTRY=X) |
| `tcmb_politika_faizi` | Sürekli (%) | İlk işlem tarihinde yürürlükteki TCMB 1 hafta vadeli repo faizi | 0 (%0,0) | TCMB (tcmb.gov.tr) |
| `onceki_30g_arz_sayisi` | Tamsayı | İlk işlem tarihinden önceki 30 günde işlem gören BIST pay halka arzı sayısı | 0 (%0,0) | Veri setinden hesaplanan |
| `log_arz_buyuklugu` | Sürekli | ln(halka_arz_buyuklugu_tl) | 0 (%0,0) | Türetilmiş |
| `log_katilimci_sayisi` | Sürekli | ln(katilimci_sayisi) | 0 (%0,0) | Türetilmiş |
| `pazar_yildiz` | İkili (0/1) | 1 = Yıldız Pazar, 0 = Ana Pazar | 0 (%0,0) | Türetilmiş |
| `dagitim_esit` | İkili (0/1) | 1 = Eşit Dağıtım, 0 = Oransal Dağıtım | 0 (%0,0) | Türetilmiş |
| `araci_kurum_ilk5` | İkili (0/1) | 1 = Eğitim kümesinde ilk 5 aracı kurumdan biri (İnfo, Halk, Tera, Deniz, A1 Capital) | 0 (%0,0) | Türetilmiş (yalnızca eğitim) |
| `sektor_* (5 kukla)` | İkili (0/1) | sektor_uretim, sektor_gida, sektor_teknoloji, sektor_enerji, sektor_finans (Referans: Hizmet ve Diğer) | 0 (%0,0) | Türetilmiş |
| `kaynak` | Metin | Gözlem bazlı doğrulama kaynak listesi | 0 (%0,0) | Derleme kaydı |
