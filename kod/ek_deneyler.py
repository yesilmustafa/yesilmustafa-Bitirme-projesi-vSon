"""Bölüm 4.6 (hiperparametre duyarlılığı) ve Bölüm 4.7 (farklı eğitim-test oranları).

Çalıştırma: python kod/ek_deneyler.py  (sonuçlar sonuclar/tablolar klasörüne yazılır)

- Duyarlılık: seçilen ayar sabit tutulur, her seferinde tek parametre değiştirilir.
  Yalnızca eğitim kümesindeki (n = 106) üç katlı zaman sıralı doğrulama kullanılır;
  test kümesine bakılmaz.
- Bölme: 60/40, 80/20 ve raporun ana bölmesi (106/19). Hiperparametreler Tablo 4.2'deki
  seçilen değerlerde sabittir; çünkü 60/40 ve 80/20'de bazı doğrulama katlarında tek
  sınıf (yalnızca tavan) bulunduğundan AUC ile yeniden ayar yapılamaz.
"""
import warnings

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.model_selection import TimeSeriesSplit

import config
from data_prep import X_y_ayir, veri_yukle
from evaluation import regresyon_olcutleri, siniflandirma_olcutleri
from models import regresyon_modelleri, siniflandirma_modelleri

warnings.filterwarnings("ignore")

# Tablo 4.2'de seçilen değerler
SECILEN_REG = {
    "RF": dict(n_estimators=500, max_depth=10, min_samples_leaf=1, max_features=1.0),
    "XGBoost": dict(n_estimators=100, max_depth=2, learning_rate=0.03, reg_lambda=1.0, subsample=1.0),
    "LightGBM": dict(n_estimators=100, num_leaves=7, learning_rate=0.03, reg_lambda=0.0, min_child_samples=20),
    "YSA (MLP)": dict(hidden_layer_sizes=(16,), alpha=0.1, learning_rate_init=0.001),
    "SVR": dict(kernel="linear", C=10.0, epsilon=1.0),
    "OLS": {},
}
SECILEN_CLF = {
    "RF": dict(n_estimators=300, max_depth=None, min_samples_leaf=1, max_features=1.0),
    "XGBoost": dict(n_estimators=100, max_depth=2, learning_rate=0.03, reg_lambda=1.0, subsample=0.8),
    "LightGBM": dict(n_estimators=100, num_leaves=7, learning_rate=0.03, reg_lambda=0.0, min_child_samples=20),
    "YSA (MLP)": dict(hidden_layer_sizes=(32,), alpha=0.001, learning_rate_init=0.001),
    "SVM": dict(kernel="linear", C=0.1),
    "Lojistik regresyon": {},
}
DENENEN = {
    "RF": dict(n_estimators=[300, 500], max_depth=[None, 6, 10], min_samples_leaf=[1, 3, 5],
               max_features=["sqrt", 0.5, 1.0]),
    "XGBoost": dict(n_estimators=[100, 300], max_depth=[2, 3, 4], learning_rate=[0.03, 0.1],
                    reg_lambda=[1.0, 5.0], subsample=[0.8, 1.0]),
    "LightGBM": dict(n_estimators=[100, 300], num_leaves=[7, 15, 31], learning_rate=[0.03, 0.1],
                     reg_lambda=[0.0, 1.0], min_child_samples=[10, 20]),
    "YSA (MLP)": dict(hidden_layer_sizes=[(16,), (32,), (16, 8)], alpha=[0.001, 0.01, 0.1],
                      learning_rate_init=[0.001, 0.01]),
    "SVM/SVR": dict(kernel=["linear", "rbf"], C=[0.1, 1.0, 10.0], epsilon=[0.1, 0.5, 1.0]),
}
BOLMELER = {"60/40": 75, "80/20": 100, "106/19": 106}


def _kur(hat, parametreler):
    return clone(hat).set_params(**{f"model__{k}": v for k, v in parametreler.items()})


def _tahmin(model, X_tr, y_tr, X_te, clf):
    model.fit(X_tr, y_tr)
    return model.predict_proba(X_te)[:, 1] if clf else model.predict(X_te)


def _cv(model, X, y, clf):
    kat = TimeSeriesSplit(n_splits=config.N_SPLITS, test_size=config.CV_TEST_SIZE)
    olc = siniflandirma_olcutleri if clf else regresyon_olcutleri
    return pd.DataFrame([olc(y.iloc[v], _tahmin(clone(model), X.iloc[t], y.iloc[t], X.iloc[v], clf))
                         for t, v in kat.split(X)]).mean()


def duyarlilik(df):
    X, yr, yc = X_y_ayir(df.iloc[:config.TRAIN_SIZE])
    reg, clf = regresyon_modelleri(), siniflandirma_modelleri()
    satirlar = []
    for ad, izgara in DENENEN.items():
        ad_r, ad_c = ("SVR", "SVM") if ad == "SVM/SVR" else (ad, ad)
        for par, degerler in izgara.items():
            for d in degerler:
                s = {"Model": ad, "Parametre": par, "Deger": str(d)}
                r = _cv(_kur(reg[ad_r][0], {**SECILEN_REG[ad_r], par: d}), X, yr, False)
                s.update({f"CV {k}": v for k, v in r.items()})
                s["Reg. secilen"] = SECILEN_REG[ad_r][par] == d
                if par in SECILEN_CLF[ad_c]:
                    c = _cv(_kur(clf[ad_c][0], {**SECILEN_CLF[ad_c], par: d}), X, yc, True)
                    s.update({f"CV {k}": v for k, v in c.items()})
                    s["Sin. secilen"] = SECILEN_CLF[ad_c][par] == d
                satirlar.append(s)
    return pd.DataFrame(satirlar)


def bolme(df):
    X, yr, yc = X_y_ayir(df)
    r_satir, c_satir = [], []
    for ad_b, n in BOLMELER.items():
        # ilk beş aracı kurum yalnızca o bölmenin eğitim kümesinden belirlenir
        Xb = X.copy()
        kurum = df["lider_araci_kurumu"].iloc[:n]
        ilk5 = kurum[kurum != "(Konsorsiyum)"].value_counts().head(5).index
        Xb["ilk5_araci_kurumu"] = df["lider_araci_kurumu"].isin(ilk5).astype(int)
        a, b = Xb.iloc[:n], Xb.iloc[n:]
        r_satir.append({"Bolme": ad_b, "Model": "Naif ortalama",
                        **regresyon_olcutleri(yr.iloc[n:], np.full(len(b), yr.iloc[:n].mean()))})
        c_satir.append({"Bolme": ad_b, "Model": "Çoğunluk sınıfı",
                        **siniflandirma_olcutleri(yc.iloc[n:], np.full(len(b), float(yc.iloc[:n].mode()[0])))})
        for ad, (hat, _) in regresyon_modelleri().items():
            r_satir.append({"Bolme": ad_b, "Model": ad, **regresyon_olcutleri(
                yr.iloc[n:], _tahmin(_kur(hat, SECILEN_REG[ad]), a, yr.iloc[:n], b, False))})
        for ad, (hat, _) in siniflandirma_modelleri().items():
            c_satir.append({"Bolme": ad_b, "Model": ad, **siniflandirma_olcutleri(
                yc.iloc[n:], _tahmin(_kur(hat, SECILEN_CLF[ad]), a, yc.iloc[:n], b, True))})
    return pd.DataFrame(r_satir), pd.DataFrame(c_satir)


def bolme_ozellikleri(df):
    """Tablo 4.15: bölmelere göre küme özellikleri."""
    satirlar = []
    for ad, n in BOLMELER.items():
        for kume, d in (("Eğitim", df.iloc[:n]), ("Test", df.iloc[n:])):
            t = d["ilk_islem_tarihi"].dt.strftime("%d.%m.%Y")
            satirlar.append({"Bolme": ad, "Kume": kume, "n": len(d), "Donem": f"{t.iloc[0]}–{t.iloc[-1]}",
                             "Ort_getiri": d["ilk_gun_getiri"].mean(), "Tavan_sayisi": d["ilk_gun_tavan"].sum(),
                             "Tavan_orani": 100 * d["ilk_gun_tavan"].mean()})
    return pd.DataFrame(satirlar)


if __name__ == "__main__":
    veri = veri_yukle()
    o = bolme_ozellikleri(veri)
    o.round(2).to_csv(config.TABLE_DIR / "tablo_4_15_bolme_ozellikleri.csv", index=False, encoding="utf-8-sig")
    print(o.round(2).to_string(index=False))
    d = duyarlilik(veri)
    r, c = bolme(veri)
    d.round(3).to_csv(config.TABLE_DIR / "tablo_4_10_4_14_duyarlilik.csv", index=False, encoding="utf-8-sig")
    r.round(3).to_csv(config.TABLE_DIR / "tablo_4_16_bolme_regresyon.csv", index=False, encoding="utf-8-sig")
    c.round(3).to_csv(config.TABLE_DIR / "tablo_4_17_bolme_siniflandirma.csv", index=False, encoding="utf-8-sig")
    print(d.round(3).to_string(index=False))
    print(r.round(3).to_string(index=False))
    print(c.round(3).to_string(index=False))
    print("\nKONTROL: 106/19 satırları rapordaki Tablo 4.6 ve 4.7 test değerleriyle aynı olmalıdır.")
