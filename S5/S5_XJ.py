
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Reading the Excel sheets
data_vg = pd.read_excel("S5_XJ.xlsx", sheet_name="S5_XJ_ID_VG")
data_vd = pd.read_excel("S5_XJ.xlsx", sheet_name="S5_XJ_ID_VD")


# 1. Normal plot: ID vs VG
plt.figure(figsize=(10, 6))

plt.plot(data_vg["VG"], data_vg["ID_10"],
         label="XJ = 10 nm")

plt.plot(data_vg["VG"], data_vg["ID_19.6"],
         label="XJ = 19.6 nm")

plt.plot(data_vg["VG"], data_vg["ID_30"],
         label="XJ = 30 nm")

plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_10: ID vs VG")
plt.legend()
plt.grid()
plt.show()


# 2. Difference plot: ID vs VG
plt.figure(figsize=(10, 6))

plt.plot(data_vg["VG"],
         data_vg["ID_10"] - data_vg["ID_19.6"],
         label="XJ = 10 nm minus nominal", linestyle="-", linewidth=2)

plt.plot(data_vg["VG"],
         data_vg["ID_30"] - data_vg["ID_19.6"],
         label="XJ = 30 nm minus nominal", linestyle="--", linewidth=2)

plt.axhline(0, color="black", linestyle=":")
plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Difference in Drain Current (A)")
plt.title("S5_10: ID-VG Difference for Different XJ Values")
plt.legend()
plt.grid()
plt.show()


# 3. Normal plot: ID vs VD
plt.figure(figsize=(10, 6))

plt.plot(data_vd["VD"], data_vd["ID_10"],
         label="XJ = 10 nm")

plt.plot(data_vd["VD"], data_vd["ID_19.6"],
         label="XJ = 19.6 nm")

plt.plot(data_vd["VD"], data_vd["ID_30"],
         label="XJ = 30 nm")

plt.xticks(np.arange(0, 2.1, 0.2))
plt.xlabel("Drain Voltage VD (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_10: ID vs VD")
plt.legend()
plt.grid()
plt.show()


# 4. Difference plot: ID vs VD
plt.figure(figsize=(10, 6))

plt.plot(data_vd["VD"],
         data_vd["ID_10"] - data_vd["ID_19.6"],
         label="XJ = 10 nm minus nominal", linestyle="-", linewidth=2)

plt.plot(data_vd["VD"],
         data_vd["ID_30"] - data_vd["ID_19.6"],
         label="XJ = 30 nm minus nominal", linestyle="--", linewidth=2)

plt.axhline(0, color="black", linestyle=":")
plt.xticks(np.arange(0, 2.1, 0.2))
plt.xlabel("Drain Voltage VD (V)")
plt.ylabel("Difference in Drain Current (A)")
plt.title("S5_10: ID-VD Difference for Different XJ Values")
plt.legend()
plt.grid()
plt.show()


# 5. Extract VTH, ION and IOFF
VGS = data_vg["VG"].to_numpy()

for column in ["ID_10", "ID_19.6", "ID_30"]:
    ID = data_vg[column].to_numpy()

    # Threshold voltage using maximum-slope method
    gm = np.gradient(ID, VGS)
    max_index = np.argmax(gm)

    start = max(0, max_index - 5)
    end = min(len(VGS), max_index + 10)

    m, b = np.polyfit(VGS[start:end], ID[start:end], 1)
    VTH = -b / m

    # ON current at maximum gate voltage
    ION = ID[np.argmax(VGS)]

    # OFF current at minimum gate voltage
    IOFF = ID[np.argmin(VGS)]

    print("\nXJ:", column)
    print("VTH  =", VTH, "V")
    print("ION  =", ION, "A")
    print("IOFF =", IOFF, "A")
