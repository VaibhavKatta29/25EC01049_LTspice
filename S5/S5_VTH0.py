import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Reading the Excel sheets
data_vg = pd.read_excel("S5_VTH0.xlsx", sheet_name="S5_VTH0_ID_VG")
data_vd = pd.read_excel("S5_VTH0.xlsx", sheet_name="S5_VTH0_ID_VD")

# Plotting ID vs VG
plt.figure()
plt.plot(data_vg["VG"], data_vg["ID_0.3"], label=r"VTH0 = 0.3 V")
plt.plot(data_vg["VG"], data_vg["ID_0.423"], label=r"VTH0 = 0.423 V")
plt.plot(data_vg["VG"], data_vg["ID_0.55"], label=r"VTH0 = 0.55 V")
plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_1: ID vs VG")
plt.legend()
plt.grid()
plt.show()

# Plotting ID vs VD
plt.figure()
plt.plot(data_vd["VD"], data_vd["ID_0.3"], label=r"VTH0 = 0.3 V")
plt.plot(data_vd["VD"], data_vd["ID_0.423"], label=r"VTH0 = 0.423 V")
plt.plot(data_vd["VD"], data_vd["ID_0.55"], label=r"VTH0 = 0.55 V")
plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Drain Voltage VD (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_1: ID vs VD")
plt.legend()
plt.grid()
plt.show()

VGS = data_vg["VG"].to_numpy()

# Extract VTH0, ION and IOFF
for column in ["ID_0.3", "ID_0.423", "ID_0.55"]:
    ID = data_vg[column].to_numpy()

    # 1. Threshold voltage using maximum-slope method
    gm = np.gradient(ID, VGS)
    max_index = np.argmax(gm)

    start = max(0, max_index - 5)
    end = min(len(VGS), max_index + 6)

    m, b = np.polyfit(VGS[start:end], ID[start:end], 1)
    VTH0 = -b / m

    # 2. ON current at maximum gate voltage
    ION = ID[np.argmax(VGS)]

    # 3. OFF current at minimum gate voltage
    IOFF = ID[np.argmin(VGS)]

    print("\nVTH0:", column)
    print("VTH0  =", VTH0, "V")
    print("ION  =", ION, "A")
    print("IOFF =", IOFF, "A")