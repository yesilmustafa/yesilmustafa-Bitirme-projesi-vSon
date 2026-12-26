# %% [markdown]
# # 04 — Deney 3: SHAP ve LIME tutarlılığı (AŞ3)
# Tablo 4.19: BETAE, QUICK ve SSAAT. Deney 1 yeniden çalıştırılır (yaklaşık 3 dakika).

# %%
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parent))  # proje kökünü yola ekle
import warnings
warnings.filterwarnings("ignore")
from data_prep import veri_yukle
df = veri_yukle()

# %%
import run_deney3
tablo = run_deney3.main(df)
tablo
