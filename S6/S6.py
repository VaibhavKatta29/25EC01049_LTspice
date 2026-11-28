
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. ID-VG COMPARISON (VDS = 0.4 V)
# ==========================================

# Read LTspice data
ltspice_vg = pd.read_csv(
    "ID_VG_VDS_0.4V.txt",
    sep="\t"
)

# Read TCAD data
tcad_vg = pd.read_csv("E5_idvg_0.4vds.csv")

# Keep data up to VG = 1.1 V
ltspice_vg = ltspice_vg[ltspice_vg["V1"] <= 1.1]
tcad_vg = tcad_vg[tcad_vg["Vg"] <= 1.1]

# Convert current from A to microamperes
ltspice_vg["ID_uA"] = ltspice_vg["Id(M1)"] * 1e6
tcad_vg["ID_uA"] = tcad_vg["Id"] * 1e6

# Plot
plt.figure(figsize=(9, 6))

plt.plot(
    ltspice_vg["V1"],
    ltspice_vg["ID_uA"],
    label="LTspice",
    linewidth=2
)

plt.plot(
    tcad_vg["Vg"],
    tcad_vg["ID_uA"],
    "o",
    markersize=3,
    label="TCAD"
)

plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Drain Current ID (µA)")
plt.title("ID-VG Comparison at VDS = 0.4 V")
plt.xlim(0, 1.1)
plt.xticks(np.arange(0, 1.11, 0.1))
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# ==========================================
# 2. ID-VD COMPARISON (VGS = 0.9 V)
# ==========================================

# Read LTspice data
ltspice_vd = pd.read_csv(
    "ID_VD_VDS_0.9V.txt",
    sep="\t"
)

# Read TCAD data
tcad_vd = pd.read_csv("E6_idvd_vgs_0.9v.csv")

# Keep data up to VD = 1.1 V
ltspice_vd = ltspice_vd[ltspice_vd["V2"] <= 1.1]
tcad_vd = tcad_vd[tcad_vd["Vd"] <= 1.1]

# Convert current from A to microamperes
ltspice_vd["ID_uA"] = ltspice_vd["Id(M1)"] * 1e6
tcad_vd["ID_uA"] = tcad_vd["Id"] * 1e6

# Plot
plt.figure(figsize=(9, 6))

plt.plot(
    ltspice_vd["V2"],
    ltspice_vd["ID_uA"],
    label="LTspice",
    linewidth=2
)

plt.plot(
    tcad_vd["Vd"],
    tcad_vd["ID_uA"],
    "o",
    markersize=3,
    label="TCAD"
)

plt.xlabel("Drain Voltage VD (V)")
plt.ylabel("Drain Current ID (µA)")
plt.title("ID-VD Comparison at VGS = 0.9 V")
plt.xlim(0, 1.1)
plt.xticks(np.arange(0, 1.11, 0.1))
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# ==========================================
# 3. ID-VG DIFFERENCE GRAPH
# ==========================================

# Interpolate TCAD current at the LTspice gate voltages
tcad_vg_interp = np.interp(
    ltspice_vg["V1"],
    tcad_vg["Vg"],
    tcad_vg["ID_uA"]
)

# Difference = LTspice - TCAD
difference_vg = ltspice_vg["ID_uA"] - tcad_vg_interp

plt.figure(figsize=(9, 6))

plt.plot(
    ltspice_vg["V1"],
    difference_vg,
    linewidth=2,
    label="LTspice - TCAD"
)

plt.axhline(0, color="black", linestyle="--")
plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Difference in ID (µA)")
plt.title("ID-VG Difference at VDS = 0.4 V")
plt.xlim(0, 1.1)
plt.xticks(np.arange(0, 1.11, 0.1))
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# ==========================================
# 4. ID-VD DIFFERENCE GRAPH
# ==========================================

# Interpolate TCAD current at the LTspice drain voltages
tcad_vd_interp = np.interp(
    ltspice_vd["V2"],
    tcad_vd["Vd"],
    tcad_vd["ID_uA"]
)

# Difference = LTspice - TCAD
difference_vd = ltspice_vd["ID_uA"] - tcad_vd_interp

plt.figure(figsize=(9, 6))

plt.plot(
    ltspice_vd["V2"],
    difference_vd,
    linewidth=2,
    label="LTspice - TCAD"
)

plt.axhline(0, color="black", linestyle="--")
plt.xlabel("Drain Voltage VD (V)")
plt.ylabel("Difference in ID (µA)")
plt.title("ID-VD Difference at VGS = 0.9 V")
plt.xlim(0, 1.1)
plt.xticks(np.arange(0, 1.11, 0.1))
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
