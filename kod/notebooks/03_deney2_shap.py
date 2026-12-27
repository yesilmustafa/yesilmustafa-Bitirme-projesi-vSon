# %% [markdown]
# # 03 — Deney 2: SHAP ile değişken önem sıralaması (AS2)
# Tablo 4.18 ve Şekil 4.2. Deney 1 yeniden çalıştırılır (yaklaşık 3 dakika).

# %%
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parent))  # proje kökünü yola ekle
import warnings
warnings.filterwarnings("ignore")
from data_prep import veri_yukle
df = veri_yukle()

# %%
import run_deney2
tablo = run_deney2.main(df)
tablo
