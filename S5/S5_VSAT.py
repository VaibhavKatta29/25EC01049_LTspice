
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Reading the Excel sheets
data_vg = pd.read_excel("S5_VSAT.xlsx", sheet_name="S5_VSAT_ID_VG")
data_vd = pd.read_excel("S5_VSAT.xlsx", sheet_name="S5_VSAT_ID_VD")

# Plotting ID vs VG
plt.figure(figsize=(10, 6))

plt.plot(data_vg["VG"], data_vg["ID_0.8e7"],
         label=r"VSAT = 0.8e7 cm/s",
         linestyle="-", linewidth=2)

plt.plot(data_vg["VG"], data_vg["ID_1.24e7"],
         label=r"VSAT = 1.24e7 cm/s",
         linestyle="--", linewidth=2)

plt.plot(data_vg["VG"], data_vg["ID_2e7"],
         label=r"VSAT = 2e7 cm/s",
         linestyle=":", linewidth=2)

plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_13: ID vs VG")
plt.legend()
plt.grid()
plt.show()


# Difference plot for ID vs VG
plt.figure(figsize=(10, 6))

plt.plot(data_vg["VG"],
         data_vg["ID_0.8e7"] - data_vg["ID_1.24e7"],
         label=r"VSAT = 0.8e7 cm/s",
         linestyle="-", linewidth=2)

plt.plot(data_vg["VG"],
         data_vg["ID_2e7"] - data_vg["ID_1.24e7"],
         label=r"VSAT = 2e7 cm/s",
         linestyle="--", linewidth=2)

plt.axhline(0, color="black", linestyle=":")
plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Difference in Drain Current (A)")
plt.title("S5_13: ID-VG Difference for Different VSAT Values")
plt.legend()
plt.grid()
plt.show()


# Plotting ID vs VD
plt.figure(figsize=(10, 6))

plt.plot(data_vd["VD"], data_vd["ID_0.8e7"],
         label=r"VSAT = 0.8e7 cm/s",
         linestyle="-", linewidth=2)

plt.plot(data_vd["VD"], data_vd["ID_1.24e7"],
         label=r"VSAT = 1.24e7 cm/s",
         linestyle="--", linewidth=2)

plt.plot(data_vd["VD"], data_vd["ID_2e7"],
         label=r"VSAT = 2e7 cm/s",
         linestyle=":", linewidth=2)

plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Drain Voltage VD (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_13: ID vs VD")
plt.legend()
plt.grid()
plt.show()


# Difference plot for ID vs VD
plt.figure(figsize=(10, 6))

plt.plot(data_vd["VD"],
         data_vd["ID_0.8e7"] - data_vd["ID_1.24e7"],
         label=r"VSAT = 0.8e7 cm/s",
         linestyle="-", linewidth=2)

plt.plot(data_vd["VD"],
         data_vd["ID_2e7"] - data_vd["ID_1.24e7"],
         label=r"VSAT = 2e7 cm/s",
         linestyle="--", linewidth=2)

plt.axhline(0, color="black", linestyle=":")
plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Drain Voltage VD (V)")
plt.ylabel("Difference in Drain Current (A)")
plt.title("S5_13: ID-VD Difference for Different VSAT Values")
plt.legend()
plt.grid()
plt.show()


# Extract VTH, ION and IOFF
VGS = data_vg["VG"].to_numpy()

for column in ["ID_0.8e7", "ID_1.24e7", "ID_2e7"]:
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

    print("\nVSAT:", column)
    print("VTH  =", VTH, "V")
    print("ION  =", ION, "A")
    print("IOFF =", IOFF, "A")
