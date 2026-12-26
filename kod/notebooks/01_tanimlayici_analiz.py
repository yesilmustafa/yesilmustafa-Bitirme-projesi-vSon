# %% [markdown]
# # 01 — Tanımlayıcı istatistikler ve keşifsel veri analizi
# Tablo 4.3, 4.4, 4.5 ve Şekil 4.1.

# %%
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parent))  # proje kökünü yola ekle
import warnings
warnings.filterwarnings("ignore")
from data_prep import veri_yukle
df = veri_yukle()

# %%
import run_eda
run_eda.main(df)
