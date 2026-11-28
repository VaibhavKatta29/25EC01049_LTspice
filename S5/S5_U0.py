import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Reading the Excel sheets
data_vg = pd.read_excel("S5_U0.xlsx", sheet_name="S5_U0_ID_VG")
data_vd = pd.read_excel("S5_U0.xlsx", sheet_name="S5_U0_ID_VD")

# Plotting ID vs VG
plt.figure()
plt.plot(data_vg["VG"], data_vg["ID_300"], label=r"U0 = 300 cm²/V·s")
plt.plot(data_vg["VG"], data_vg["ID_491"], label=r"U0 = 491 cm²/V·s")
plt.plot(data_vg["VG"], data_vg["ID_700"], label=r"U0 = 700 cm²/V·s")
plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_12: ID vs VG")
plt.legend()
plt.grid()
plt.show()

# Plotting ID vs VD
plt.figure()
plt.plot(data_vd["VD"], data_vd["ID_300"], label=r"U0 = 300 cm²/V·s")
plt.plot(data_vd["VD"], data_vd["ID_491"], label=r"U0 = 491 cm²/V·s")
plt.plot(data_vd["VD"], data_vd["ID_700"], label=r"U0 = 700 cm²/V·s")
plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Drain Voltage VD (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_12: ID vs VD")
plt.legend()
plt.grid()
plt.show()

VGS = data_vg["VG"].to_numpy()

# Extract VTH, ION and IOFF
for column in ["ID_300", "ID_491", "ID_700"]:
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

    print("\nU0:", column)
    print("VTH  =", VTH, "V")
    print("ION  =", ION, "A")
    print("IOFF =", IOFF, "A")