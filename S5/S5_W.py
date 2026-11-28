import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Reading the Excel sheets
data_vg = pd.read_excel("S5_W.xlsx", sheet_name="S5_W_ID_VG")
data_vd = pd.read_excel("S5_W.xlsx", sheet_name="S5_W_ID_VD")

# Plotting ID vs VG
plt.figure()
plt.plot(data_vg["VG"], data_vg["ID_0.5"], label=r"W = 0.5 µm")
plt.plot(data_vg["VG"], data_vg["ID_1"], label=r"W = 1 µm")
plt.plot(data_vg["VG"], data_vg["ID_2"], label=r"W = 2 µm")
plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_6: ID vs VG")
plt.legend()
plt.grid()
plt.show()

# Plotting ID vs VD
plt.figure()
plt.plot(data_vd["VD"], data_vd["ID_0.5"], label=r"W = 0.5 µm")
plt.plot(data_vd["VD"], data_vd["ID_1"], label=r"W = 1 µm")
plt.plot(data_vd["VD"], data_vd["ID_2"], label=r"W = 2 µm")
plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Drain Voltage VD (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_6: ID vs VD")
plt.legend()
plt.grid()
plt.show()

VGS = data_vg["VG"].to_numpy()

# Extract VTH, ION and IOFF
for column in ["ID_0.5", "ID_1", "ID_2"]:
    ID = data_vg[column].to_numpy()

    # 1. Threshold voltage using maximum-slope method
    gm = np.gradient(ID, VGS)
    max_index = np.argmax(gm)

    start = max(0, max_index - 5)
    end = min(len(VGS), max_index + 6)

    m, b = np.polyfit(VGS[start:end], ID[start:end], 1)
    VTH = -b / m

    # 2. ON current at maximum gate voltage
    ION = ID[np.argmax(VGS)]

    # 3. OFF current at minimum gate voltage
    IOFF = ID[np.argmin(VGS)]

    print("\nW:", column)
    print("VTH  =", VTH, "V")
    print("ION  =", ION, "A")
    print("IOFF =", IOFF, "A")