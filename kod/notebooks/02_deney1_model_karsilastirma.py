# %% [markdown]
# # 02 — Deney 1: algoritmaların karşılaştırmalı başarımı (AS1)
# Tablo 4.2, 4.6, 4.7, 4.8, 4.9 ve tüm model çiftleri için DM/Wilcoxon testleri.

# %%
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parent))  # proje kökünü yola ekle
import warnings
warnings.filterwarnings("ignore")
from data_prep import veri_yukle
df = veri_yukle()

# %%
import run_deney1
d1 = run_deney1.main(df)
