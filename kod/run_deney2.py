"""Deney 2 (AS2): seçilen RF modelinde TreeSHAP küresel önem (Tablo 4.18, Şekil 4.2)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import config
from data_prep import veri_yukle
from experiment import deney1_yurut
from xai_analysis import shap_kuresel


ETIKETLER = {
    "onceki_30gun_arz_sayisi": "Önceki 30 gün arz sayısı",
    "katilimci_sayisi_ln": "Katılımcı sayısı (ln)",
    "sektor_gida": "Sektör: Gıda",
    "politika_faizi": "TCMB politika faizi (%)",
    "bist100_30g_getiri": "BIST 100 30 günlük getiri (%)",
    "halka_arz_fiyati": "Halka arz fiyatı (TL)",
    "arz_buyuklugu_ln": "Arz büyüklüğü (ln TL)",
    "ilk5_araci_kurumu": "İlk 5 aracı kurum",
    "sektor_uretim": "Sektör: Üretim",
    "halka_arz_iskontosu": "Halka arz iskontosu (%)",
    "yildiz_pazar": "Yıldız Pazar",
    "usdtry_30g_degisim": "USD/TRY 30 günlük değişim (%)",
    "sektor_enerji": "Sektör: Enerji",
    "sektor_finans": "Sektör: Finans",
    "sektor_teknoloji": "Sektör: Teknoloji",
    "esit_dagitim": "Eşit dağıtım",
}


def sekil_4_2(tablo):
    """Şekil 4.2: ortalama |SHAP| değerine göre küresel değişken önemi (yatay çubuk)."""
    adlar = [ETIKETLER.get(a, a) for a in tablo["degisken"]][::-1]
    degerler = tablo["ort_mutlak_shap"].values[::-1]
    fig, ax = plt.subplots(figsize=(9, 6.2), dpi=300)
    y = range(len(adlar))
    ax.barh(y, degerler, color="#215b8a", height=0.72)
    ax.set_yticks(list(y))
    ax.set_yticklabels(adlar, fontsize=11)
    ust = degerler.max() * 1.15
    for yi, v in zip(y, degerler):
        ax.text(v + ust * 0.012, yi, f"{v:.3f}".replace(".", ","), va="center", fontsize=9.5)
    ax.set_xlim(0, ust)
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",")))
    ax.set_xlabel("Ortalama |SHAP| değeri (ilk gün getirisine katkı, yüzde puan)", fontsize=11)
    ax.grid(axis="x", ls="--", alpha=0.4)
    ax.set_axisbelow(True)
    for k in ("top", "right"):
        ax.spines[k].set_visible(False)
    fig.tight_layout()
    fig.savefig(config.FIGURE_DIR / "sekil_4_2_shap_onem.png", dpi=300)
    plt.close(fig)


def main(df=None, d1=None):
    df = veri_yukle() if df is None else df
    d1 = deney1_yurut(df) if d1 is None else d1
    tablo, degerler, Xt, adlar = shap_kuresel(d1["secili_reg_model"], d1["X_te"])

    tablo.round(4).to_csv(config.TABLE_DIR / "tablo_4_18_shap_kuresel.csv", index=False)
    print("== Tablo 4.18 – SHAP küresel değişken önem sıralaması ==")
    print(tablo[tablo["ort_mutlak_shap"] > 0].round(4).to_string(index=False))

    sekil_4_2(tablo)
    print(f"\nŞekil 4.2 kaydedildi: {config.FIGURE_DIR / 'sekil_4_2_shap_onem.png'}")
    return tablo


if __name__ == "__main__":
    main()
