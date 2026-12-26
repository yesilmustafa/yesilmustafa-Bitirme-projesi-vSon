"""Deney 1 çıktıları: Tablo 4.2 (hiperparametreler), 4.6, 4.7, 4.8, 4.9."""
import pandas as pd

import config
from data_prep import veri_yukle
from experiment import deney1_yurut


def hiperparametre_tablosu(en_iyi_param):
    return pd.DataFrame([{"Model": m, "Secilen degerler": str(p)}
                         for m, p in en_iyi_param.items()])


def main(df=None):
    df = veri_yukle() if df is None else df
    d1 = deney1_yurut(df)

    d1["reg_tablo"].round(3).to_csv(config.TABLE_DIR / "tablo_4_6_regresyon.csv", index=False)
    d1["clf_tablo"].round(3).to_csv(config.TABLE_DIR / "tablo_4_7_siniflandirma.csv", index=False)
    d1["karisiklik"].to_csv(config.TABLE_DIR / "tablo_4_8_karisiklik.csv")
    d1["test_tablo"].round(4).to_csv(config.TABLE_DIR / "tablo_4_9_anlamlilik.csv", index=False)
    hiperparametre_tablosu(d1["en_iyi_param_reg"]).to_csv(
        config.TABLE_DIR / "tablo_4_2_regresyon_secilen.csv", index=False)
    hiperparametre_tablosu(d1["en_iyi_param_clf"]).to_csv(
        config.TABLE_DIR / "tablo_4_2_siniflandirma_secilen.csv", index=False)

    d1["cift_test_reg"].round(4).to_csv(config.TABLE_DIR / "tum_ciftler_regresyon.csv", index=False)
    d1["cift_test_clf"].round(4).to_csv(config.TABLE_DIR / "tum_ciftler_siniflandirma.csv", index=False)

    print("== Tablo 4.6 – Regresyon (CV RMSE'ye göre) ==")
    print(d1["reg_tablo"].round(3).to_string(index=False))
    print("\n== Tablo 4.7 – Sınıflandırma (CV AUC'ye göre) ==")
    print(d1["clf_tablo"].round(3).to_string(index=False))
    print("\n== Tablo 4.8 – Karışıklık matrisi ==")
    print(d1["karisiklik"].to_string())
    print("\n== Tablo 4.9 – Anlamlılık testleri ==")
    print(d1["test_tablo"].round(4).to_string(index=False))
    print("\nSeçilen modeller:", d1["secili_reg_adi"], "/", d1["secili_clf_adi"])
    print("\nTüm model çiftleri – regresyon DM/Wilcoxon:")
    print(d1["cift_test_reg"].round(4).to_string(index=False))
    print("\nTüm model çiftleri – sınıflandırma DM/Wilcoxon:")
    print(d1["cift_test_clf"].round(4).to_string(index=False))
    return d1


if __name__ == "__main__":
    main()
