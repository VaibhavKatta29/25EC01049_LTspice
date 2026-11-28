import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Reading the Excel sheets
data_vg = pd.read_excel("S5_NSD.xlsx", sheet_name="S5_NSD_ID_VG")
data_vd = pd.read_excel("S5_NSD.xlsx", sheet_name="S5_NSD_ID_VD")

# Plotting ID vs VG
plt.plot(data_vg["VG"], data_vg["ID_5e19"],
         label=r"NSD = 5e19 cm$^{-3}$",
         linestyle="-", linewidth=2)

plt.plot(data_vg["VG"], data_vg["ID_2e20"],
         label=r"NSD = 2e20 cm$^{-3}$",
         linestyle="--", linewidth=2)

plt.plot(data_vg["VG"], data_vg["ID_5e20"],
         label=r"NSD = 5e20 cm$^{-3}$",
         linestyle=":", linewidth=2)

plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_9: ID vs VG")
plt.legend()
plt.grid(True)
plt.show()


plt.figure(figsize=(10, 6))

plt.plot(
    data_vg["VG"],
    data_vg["ID_5e19"] - data_vg["ID_2e20"],
    label=r"5e19 - 2e20 cm$^{-3}$"
)

plt.plot(
    data_vg["VG"],
    data_vg["ID_5e20"] - data_vg["ID_2e20"],
    label=r"5e20 - 2e20 cm$^{-3}$"
)

plt.axhline(0, color="black", linestyle="--")
plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Difference in Drain Current (A)")
plt.title("S5_9: Drain Current Difference")
plt.legend()
plt.grid(True)
plt.show()


# Plotting ID vs VD

plt.figure(figsize=(10, 6))

plt.plot(data_vd["VD"], data_vd["ID_5e19"],
         label=r"NSD = 5e19 cm$^{-3}$",
         linestyle="-", linewidth=2)

plt.plot(data_vd["VD"], data_vd["ID_2e20"],
         label=r"NSD = 2e20 cm$^{-3}$",
         linestyle="--", linewidth=2)

plt.plot(data_vd["VD"], data_vd["ID_5e20"],
         label=r"NSD = 5e20 cm$^{-3}$",
         linestyle=":", linewidth=2)

plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Drain Voltage VD (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S5_9: ID vs VD")
plt.legend()
plt.grid()
plt.show()


plt.figure(figsize=(10, 6))

plt.plot(
    data_vd["VD"],
    data_vd["ID_5e19"] - data_vd["ID_2e20"],
    label=r"5e19 - 2e20 cm$^{-3}$"
)

plt.plot(
    data_vd["VD"],
    data_vd["ID_5e20"] - data_vd["ID_2e20"],
    label=r"5e20 - 2e20 cm$^{-3}$"
)

plt.axhline(0, color="black", linestyle="--")
plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Drain Voltage VD (V)")
plt.ylabel("Difference in Drain Current (A)")
plt.title("S5_9: ID vs VD Current Difference")
plt.legend()
plt.grid()
plt.show()


VGS = data_vg["VG"].to_numpy()

# Extract VTH, ION and IOFF
for column in ["ID_5e19", "ID_2e20", "ID_5e20"]:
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

    print("\nNSD:", column)
    print("VTH  =", VTH, "V")
    print("ION  =", ION, "A")
    print("IOFF =", IOFF, "A")


for column in ["ID_5e19", "ID_2e20", "ID_5e20"]:
    ID = data_vg[column].to_numpy()

    # Select the subthreshold region (positive drain currents only)
    mask = (ID > 0) & (ID < 1e-6)

    VG_sub = VGS[mask]
    ID_sub = ID[mask]

    # Calculate SS only if enough points are available
    if len(ID_sub) >= 2:
        m, b = np.polyfit(np.log10(ID_sub), VG_sub, 1)
        SS = m * 1000  # Convert V/decade to mV/decade

        print("\nNSD:", column)
        print("SS =", SS, "mV/dec")
    else:
        print("\nNSD:", column)
        print("Not enough points to calculate SS.")