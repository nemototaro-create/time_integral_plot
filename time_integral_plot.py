#%%
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("out_pvs/BMLDCCT_CURRENT.csv")

df['time']=pd.to_datetime(df['Timestamp'])

#t_start = pd.to_datetime("2025-11-25 0:42:00")
#t_end   = pd.to_datetime("2025-11-25 0:55:00")

#mask = (df['trigger_time'] >= t_start) & (df['trigger_time'] <= t_end)
#df_sel = df[mask]

plt.figure(figsize=(20,6))
#plt.scatter(df_sel['trigger_time'], df_sel['integral'], s=20)
plt.scatter(df['time'], df['BMLDCCT:CURRENT'], s=20)
plt.xlabel('Time')
plt.ylabel('LER_CURRENT')
#plt.ylim(0,2e-7)
#plt.title('D12V4')
plt.grid(True)
plt.show()

# %%
#pdf出力、波形(D3V4)
import glob
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

DIR = "./D12V4_12_15"   # 波形フォルダ
SKIP = 10               # 10個に1個だけプロット

# 読み取り
files = sorted(glob.glob(f"{DIR}/*.txt"))

# PDF 出力
with PdfPages(f"{DIR}/waveforms.pdf") as pdf:
    fig = None
    idx = 0

    for i, fname in enumerate(files):
        if i % SKIP != 0:
            continue  # 10 個に 1 個だけ表示

        # txt 読み込み
        try:
            data = np.loadtxt(fname, skiprows=1)
        except:
            print(f"Cannot read: {fname}")
            continue

        if data.ndim < 2 or data.shape[1] < 2:
            continue

        t = data[:, 0]
        v = data[:, 1]

        # 新しいページが必要なとき
        if idx % 8 == 0:
            if fig is not None:
                pdf.savefig(fig)
            fig, axes = plt.subplots(2, 4, figsize=(11, 8.5))
            axes = axes.flatten()
            plt.subplots_adjust(hspace=0.4, wspace=0.3)

        ax = axes[idx % 8]
        ax.plot(t, v)
        ax.set_title(fname.split("/")[-1], fontsize=8)
        ax.set_xlabel("Time [s]")
        ax.set_ylabel("Voltage [V]")
        #ax.set_xlim(0.0000,0.0002)

        idx += 1

    # 最後のページを保存
    if fig is not None:
        pdf.savefig(fig)

print("PDF 出力完了：", f"{DIR}/waveforms.pdf")


# %%
#pdf出力、波形,横長
import glob
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

DIR = "./ECLTRG_HER_1M_4_16"   # 波形フォルダ
SKIP = 1             # 10個に1個だけプロット

# 読み取り
files = sorted(glob.glob(f"{DIR}/*.txt"))

# PDF 出力
with PdfPages(f"{DIR}/waveforms.pdf") as pdf:
    fig = None
    idx = 0

    for i, fname in enumerate(files):
        if i % SKIP != 1:
            continue  # 10 個に 1 個だけ表示

        # txt 読み込み
        try:
            data = np.loadtxt(fname, skiprows=1)
        except:
            print(f"Cannot read: {fname}")
            continue

        if data.ndim < 2 or data.shape[1] < 2:
            continue

        t = data[:, 0]
        v = data[:, 1]

        # 新しいページが必要なとき
        if idx % 4 == 0:
            if fig is not None:
                pdf.savefig(fig)
            fig, axes = plt.subplots(4, 1, figsize=(22, 17))
            axes = axes.flatten()
            plt.subplots_adjust(hspace=0.4, wspace=0.3)

        ax = axes[idx % 4]
        ax.plot(t, v,linewidth=0.5, antialiased=True)
        ax.set_title(fname.split("/")[-1], fontsize=8)
        ax.set_xlabel("Time [s]")
        ax.set_ylabel("Voltage [V]")
        ##ax.set_xlim(0.000105,0.000115)
        ##ax.set_ylim(-0.05,0.1)

        idx += 1

    # 最後のページを保存
    if fig is not None:
        pdf.savefig(fig)

print("PDF 出力完了：", f"{DIR}/waveforms.pdf")

#%%
#plt.show出力
import glob
import numpy as np
import matplotlib.pyplot as plt

DIR = "./ECLTRG_LER_1M_0508"
SKIP = 1

files = sorted(glob.glob(f"{DIR}/*.txt"))

fig = None
idx = 0

for i, fname in enumerate(files):
    if i % SKIP != 0:
        continue

    try:
        data = np.loadtxt(fname, skiprows=1)
    except:
        print(f"Cannot read: {fname}")
        continue

    if data.ndim < 2 or data.shape[1] < 2:
        continue

    t = data[:, 0]
    v = data[:, 1]

    # ---- 新しいページ開始 ----
    if idx % 4 == 0:
        if fig is not None:
            plt.tight_layout()
            plt.show()   # ←ここがPDFの代わり

        fig, axes = plt.subplots(4, 1, figsize=(22, 17))
        axes = axes.flatten()
        plt.subplots_adjust(hspace=0.4, wspace=0.3)

    ax = axes[idx % 4]
    ax.plot(t, v, linewidth=0.5, antialiased=True)
    ax.set_title(fname.split("/")[-1], fontsize=8)
    ax.set_xlabel("Time [s]")
    ax.set_ylabel("Voltage [V]")

    # 必要なら
    # ax.set_xlim(0.000105,0.000115)
    # ax.set_ylim(-0.05,0.1)

    idx += 1

# ---- 最後のページ表示 ----
if fig is not None:
    plt.tight_layout()
    plt.show()

print("✅ 表示完了")
# %%
#baseline出力
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("D3V4_11_14_new/baseline.csv")

df["time"] = pd.to_datetime(df["filename"].str.replace(".txt", ""), 
                            format="%Y-%m-%d_%H-%M-%S")

df = df.sort_values("time")

plt.figure(figsize=(10,4))
plt.plot(df["time"], df["baseline"], marker="o")
plt.xlabel("Time")
plt.ylabel("Baseline")
plt.title("Baseline Time Series")
plt.grid(True)
plt.tight_layout()
plt.show()

# %%
#pvとlocal積分比較
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# CSV読み込み
df1 = pd.read_csv("D12V4_12_15/result_thre30mV.csv", parse_dates=["trigger_time"])
df2 = pd.read_csv("2025-12-15HER.csv", parse_dates=["Timestamp"])

# 対応する列をfloatに変換
df2["CLAWS_INJ:D12:PS3000:A:IntegralTotal"] = pd.to_numeric(
    df2["CLAWS_INJ:D12:PS3000:A:IntegralTotal"], errors="coerce"
)

# NaN削除
df1 = df1.dropna(subset=["integral"])
df2 = df2.dropna(subset=["CLAWS_INJ:D12:PS3000:A:IntegralTotal"])

# df1の最後の点を除く
df1 = df1.iloc[:-1]

# 時間範囲を指定
t_start = pd.to_datetime("2025-12-15 14:30:40")
t_end   = pd.to_datetime("2025-12-15 14:35:00")
mask = (df1["trigger_time"] >= t_start) & (df1["trigger_time"] <= t_end)
df1_sel = df1[mask]

# df1_selに対応するdf2の最も近い時刻を探す
df2_index = df2["Timestamp"].searchsorted(df1_sel["trigger_time"])
df2_index = np.clip(df2_index, 0, len(df2)-1)

diffs = []
times = []

for i, idx in enumerate(df2_index):
    t1 = df1_sel["trigger_time"].iloc[i]
    val1 = df1_sel["integral"].iloc[i]
    
    t2 = df2["Timestamp"].iloc[idx]
    val2 = df2["CLAWS_INJ:D12:PS3000:A:IntegralTotal"].iloc[idx]
    
    diffs.append(((val1 - val2)/((val1+val2)/2))*100)
    times.append(t1)

# プロット
plt.figure(figsize=(10,5))
plt.plot(times, diffs, marker='o', linestyle='-')
plt.xlabel("Time")
plt.ylabel("Integral difference (%)")
plt.title("Integral difference vs time")
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
#plt.ylim(-0.01,0.01)
plt.show()


# %%
import pandas as pd
import matplotlib.pyplot as plt

# CSV読み込み
df = pd.read_csv("2025-12-15HER.csv")

# Timestamp を datetime 型に変換
df['Timestamp'] = pd.to_datetime(df['Timestamp'])

# CLAWS_INJ:D12:PS3000:A:IntegralTotal を float 型に変換
df['IntegralTotal'] = pd.to_numeric(df['CLAWS_INJ:D12:PS3000:A:IntegralTotal'], errors='coerce')

# プロット
plt.figure(figsize=(12,6))
plt.scatter(df['Timestamp'], df['IntegralTotal'], s=20, color='blue')
plt.xlabel('Time')
plt.ylabel('CLAWS_INJ:D12:PS3000:A:IntegralTotal [V*s]')
plt.title('CLAWS_INJ:D12:PS3000:A:IntegralTotal vs Time')
plt.grid(True)
plt.show()

# %%
#pdf出力ver2
import glob
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from datetime import datetime
import os

DIR = "./D6V1_12_18"
SKIP = 1

TIME_START = datetime(2025, 12, 18, 15, 00, 00)
TIME_END   = datetime(2025, 12, 18, 15, 00, 30)

def parse_time_from_filename(fname):
    base = os.path.splitext(os.path.basename(fname))[0]
    date_part, subsec = base.rsplit("-", 1)
    usec = int(subsec[:6])
    dt = datetime.strptime(date_part, "%Y-%m-%d_%H-%M-%S")
    return dt.replace(microsecond=usec)

files = sorted(glob.glob(f"{DIR}/*.txt"))

with PdfPages(f"{DIR}/waveforms_selected.pdf") as pdf:
    fig = None
    idx = 0

    for i, fname in enumerate(files):

        file_time = parse_time_from_filename(fname)

        # ---- 時刻でファイル選別 ----
        if not (TIME_START <= file_time <= TIME_END):
            continue

        if i % SKIP != 0:
            continue

        try:
            data = np.loadtxt(fname, skiprows=1)
        except Exception as e:
            print(f"Cannot read: {fname} ({e})")
            continue

        if data.ndim < 2 or data.shape[1] < 2:
            continue

        t = data[:, 0]
        v = data[:, 1]

        if idx % 4 == 0:
            if fig is not None:
                pdf.savefig(fig)
                plt.close(fig)
            fig, axes = plt.subplots(4, 1, figsize=(22, 17))
            axes = axes.flatten()
            plt.subplots_adjust(hspace=0.4)

        ax = axes[idx % 4]
        ax.plot(t, v, linewidth=0.5)
        ax.set_title(f"{os.path.basename(fname)} ({file_time})", fontsize=8)
        ax.set_xlabel("Time [s]")
        ax.set_ylabel("Voltage [V]")

        idx += 1

    if fig is not None:
        pdf.savefig(fig)
        plt.close(fig)

print("PDF 出力完了")

#%%
#2/14データ可視化
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

file = "2026-2-14.csv"

df = pd.read_csv(file)

df["Timestamp"] = pd.to_datetime(df["Timestamp"])

rename_dict = {
    "BMLDCCT:CURRENT":"LER_CURRENT",
    "CLAWS_INJ:D5:PS3000:A:IntegralTotal": "D3V4",
    "CLAWS_INJ:D5:PS3000:B:IntegralTotal": "D5V1",
    "CLAWS_INJ:D7:PS3000:D:IntegralTotal": "D6V1",
    "B2_BEAST:CLAWS_INJ:EhutL:PS3000:A:IntegralTotal": "D2V1",
    "COLRM:INJ_EFF:BCM1":"INJECTION EFFICIENCY",
    "CLAWS_INJ:D7:PS3000:D:Integral_0to1ms":"D6V1_Early Components",
    "CLAWS_INJ:D7:PS3000:D:Integral_1to40ms":"D6V1_Slow Components"
}

df = df.rename(columns=rename_dict)
cols = list(rename_dict.values())

t0 = df["Timestamp"].iloc[0]
t_start=pd.Timestamp("2026-02-14 09:00:00")
t_end=pd.Timestamp("2026-02-14 13:45:00")
df=df[(df["Timestamp"]>=t_start)&(df["Timestamp"]<=t_end)]
plt.figure(figsize=(16,4))

mask1 = df["LER_CURRENT"] > 0
mask2 = df["INJECTION EFFICIENCY"] > 0
ax1=plt.gca()
line1, = ax1.plot(df["Timestamp"][mask1], df["LER_CURRENT"][mask1],
                  color="gray", label="Current")

plt.ylabel("Current (mA)", color="black",fontsize=20)

ax2 = plt.gca().twinx()
line2, = ax2.plot(df["Timestamp"][mask2], df["INJECTION EFFICIENCY"][mask2],
                  color="brown", linestyle="--", label="Efficiency")
ax2.set_ylabel("Efficiency (%)", color="brown",fontsize=20)

plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
plt.tick_params(axis='x',labelsize=16)
ax1.tick_params(axis='y',labelsize=20)
ax2.tick_params(axis='y',labelsize=20)
plt.xlabel("Time", fontsize=16)

# 👇 legend統合
lines = [line1, line2]
labels = [l.get_label() for l in lines]

#plt.legend(lines, labels,
#           bbox_to_anchor=(1.05, 1),
#           loc="upper left",
#          fontsize=20)

plt.grid(alpha=0.3)

# 👇 これ超重要
plt.tight_layout(rect=[0,0,1,1])

plt.show()
d6_cols=["D6V1","D6V1_Early Components","D6V1_Slow Components"]
colors2=["blue","red","green"]
label_map={
    "D6V1":"Total",
    "D6V1_Early Components":"Early",
    "D6V1_Slow Components":"Slow"
}
plt.figure(figsize=(8,5))

for i, col in enumerate(d6_cols):
    mask = df[col] > 0
    plt.scatter(df["Timestamp"][mask], df[col][mask], label=label_map[col], color=colors2[i],alpha=0.3)

plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
plt.tick_params(axis='x',labelsize=16)

plt.xlabel("Time",fontsize=16)
plt.ylabel("D6V1 Integrated Value (V·s)",fontsize=16)
plt.legend(fontsize=14)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

cols = ["D2V1", "D3V4", "D5V1", "D6V1"] 
colors = ["red","orange","purple","blue"] 
fig, axs = plt.subplots(len(cols), 1, figsize=(8,8), sharex=True) 
for i, col in enumerate(cols): 
    mask = df[col] > 0 
    axs[i].plot(df["Timestamp"][mask], df[col][mask], color=colors[i]) 
    #axs[i].set_ylabel("Beam Loss(V·s)",fontsize=12) 
    axs[i].grid(alpha=0.3) 
    axs[-1].xaxis.set_major_formatter(mdates.DateFormatter('%H:%M')) 
    plt.tick_params(axis='x',labelsize=16)
    axs[-1].set_xlabel("Time", fontsize=16) 
plt.tight_layout() 
plt.show()



# %%
#学振の図
import matplotlib.pyplot as plt
import numpy as np
# =========================
# データ
# =========================

# 測定値
B_meas = 4.4e-7
stat_err = 1.9e-7
syst_err = 1.0e-7

# 合成誤差（quadrature）
total_err = np.sqrt(stat_err**2 + syst_err**2)

# 理論予測
B_th = 4.18e-7
B_th_err = 0.44e-7

# 5σの目安（現在2.4σ → スケーリング）
sigma_now = 2.4
sigma_target = 5.0
scale = sigma_now / sigma_target

err_5sigma = total_err * scale

# 17σの目安（現在2.4σ → スケーリング）
sigma_now = 2.4
sigma_target = 17
scale = sigma_now / sigma_target

err_17sigma = total_err * scale

# =========================
# プロット
# =========================

fig, ax = plt.subplots(figsize=(8,5))

# 理論帯
x = np.linspace(0, 1, 100)
ax.fill_between(x, 
                B_th - B_th_err, 
                B_th + B_th_err, 
                alpha=0.2, 
                label="SM prediction")

# 測定値（現在）
ax.errorbar([], [], 
            yerr=[], 
            fmt='o', 
            color='black',
            label="Measurement")

ax.errorbar(0.2, B_meas, 
            yerr=total_err, 
            fmt='o', 
            capsize=5)

# 測定値（5σ想定）
ax.errorbar(0.5, B_meas, 
            yerr=err_5sigma, 
            fmt='o', 
            capsize=5, 
            linestyle='--')

# 測定値（17σ想定）
ax.errorbar(0.8, B_meas, 
            yerr=err_17sigma, 
            fmt='o', 
            capsize=5, 
            linestyle='--')

# 見た目調整
ax.set_xlim(0,1)
ax.set_ylim(0,1e-6)
ax.set_xticks([])
#ax.set_ylabel("Branching Fraction",fontsize=18)
ax.tick_params(labelsize=18)
#ax.legend()
ax.grid(alpha=0.3)

plt.tight_layout()
plt.show()
# %%
