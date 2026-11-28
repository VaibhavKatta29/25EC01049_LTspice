
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Reading the Excel sheets
data_vg = pd.read_excel("S5_L.xlsx", sheet_name="S5_L_ID_VG")
data_vd = pd.read_excel("S5_L.xlsx", sheet_name="S5_L_ID_VD")

# Plotting ID vs VG
plt.figure()
plt.plot(data_vg["VG"], data_vg["ID_55n"], label="L = 55 nm")
plt.plot(data_vg["VG"], data_vg["ID_65n"], label="L = 65 nm")
plt.plot(data_vg["VG"], data_vg["ID_100n"], label="L = 100 nm")
plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_3: ID vs VG")
plt.legend()
plt.grid()
plt.show()

# Plotting ID vs VD
plt.figure()
plt.plot(data_vd["VD"], data_vd["ID_55n"], label="L = 55 nm")
plt.plot(data_vd["VD"], data_vd["ID_65n"], label="L = 65 nm")
plt.plot(data_vd["VD"], data_vd["ID_100n"], label="L = 100 nm")
plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Drain Voltage VD (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_3: ID vs VD")
plt.legend()
plt.grid()
plt.show()

VGS = data_vg["VG"].to_numpy()

# Extract VTH, ION and IOFF
for column in ["ID_55n", "ID_65n", "ID_100n"]:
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

    print("\nChannel:", column)
    print("VTH  =", VTH, "V")
    print("ION  =", ION, "A")
    print("IOFF =", IOFF, "A")

# Extract Subthreshold Swing (SS) for all channel lengths

for column in ["ID_55n", "ID_65n", "ID_100n"]:
    ID = data_vg[column].to_numpy()

    # Select the subthreshold region (positive drain currents only)
    mask = (ID > 0) & (ID < 1e-6)

    VG_sub = VGS[mask]
    ID_sub = ID[mask]

    # Calculate SS only if enough points are available
    if len(ID_sub) >= 2:
        m, b = np.polyfit(np.log10(ID_sub), VG_sub, 1)
        SS = m * 1000  # Convert V/decade to mV/decade

        print("\nChannel:", column)
        print("SS =", SS, "mV/dec")
    else:
        print("\nChannel:", column)
        print("Not enough points to calculate SS.")