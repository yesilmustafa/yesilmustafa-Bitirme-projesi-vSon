"""veri/ipo_dataset.csv dosyasından analiz kodunun beklediği iki girdi dosyasını üretir.

- veri/bist_ipo_veri.csv   : model örneklemi (model_orneklemi = 1; n = 125)
- veri/tum_pay_arzlari.csv : tüm pay halka arzları (N = 143); önceki 30 gün arz sayısı için

Çalıştırma: python kod/hazirla_veri.py
"""
import pandas as pd

import config

SEKTOR = {"Üretim": "Uretim", "Gıda": "Gida", "Teknoloji": "Teknoloji",
          "Enerji": "Enerji", "Finans": "Finans", "Hizmet ve Diğer": "Hizmet_Diger"}


def main():
    ham = pd.read_csv(config.DATA_DIR / "ipo_dataset.csv")
    tarih = pd.to_datetime(ham["ilk_islem_tarihi"]).dt.strftime("%d.%m.%Y")

    m = ham[ham["model_orneklemi"] == 1]
    veri = pd.DataFrame({
        "kod": m["islem_kodu"],
        "ilk_islem_tarihi": tarih[m.index],
        "halka_arz_fiyati": m["halka_arz_fiyati"],
        "ilk_gun_kapanis_fiyati": m["ilk_gun_kapanis"],
        "satis_nominal_pay": m["satilan_pay_adedi"],
        "katilimci_sayisi": m["katilimci_sayisi"],
        "halka_arz_iskontosu": m["iskonto_orani"],
        "yildiz_pazar": m["pazar_yildiz"],
        "dagitim_yontemi": m["dagitim_esit"].map({1: "esit", 0: "oransal"}),
        "lider_araci_kurumu": m["araci_kurum"],
        "sektor": m["sektor"].map(SEKTOR),
        "bist100_30g_getiri": m["bist100_30g_getiri"],
        "usdtry_30g_degisim": m["usdtry_30g_degisim"],
        "politika_faizi": m["tcmb_politika_faizi"],
    })
    if veri["sektor"].isna().any():
        raise ValueError("Tanımsız sektör adı var.")
    veri.to_csv(config.DATA_FILE, index=False)

    pd.DataFrame({"kod": ham["islem_kodu"], "ilk_islem_tarihi": tarih}).to_csv(
        config.TUM_ARZLAR_FILE, index=False)
    print(f"{config.DATA_FILE.name}: {len(veri)} satır; {config.TUM_ARZLAR_FILE.name}: {len(ham)} satır")


if __name__ == "__main__":
    main()
