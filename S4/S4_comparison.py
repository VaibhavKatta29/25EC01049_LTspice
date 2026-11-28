
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read LTspice data
data_original = pd.read_csv(
    r"c:/Users/Vaibhav Katta/OneDrive/Documents/EDA LAB PROJECTS/LTSPICE_65NM/S2/S2_VDS_1.1V.txt",
    sep=r"\s+"
)

data_no_ua_ub = pd.read_csv(
    "S4_NO_UA_UB_VDS_1.1V.txt", sep=r"\s+"
)

data_100vsat = pd.read_csv(
    "S4_100VSAT_VDS_1.1V.txt", sep=r"\s+"
)

# Read TCAD data
tcad_original = pd.read_csv("E7_id_vg_ORG.csv")
tcad_no_enormal = pd.read_csv("E7_id_vg_NoEnormal.csv")
tcad_no_hfs = pd.read_csv("E7_id_vg_NoHFS.csv")

# Keep TCAD data within the common gate-voltage range
tcad_original = tcad_original[tcad_original["VG"] <= 1.1]
tcad_no_enormal = tcad_no_enormal[tcad_no_enormal["VG"] <= 1.1]
tcad_no_hfs = tcad_no_hfs[tcad_no_hfs["VG"] <= 1.1]

# Create one graph
plt.figure(figsize=(10, 6))

# LTspice curves: solid lines
plt.plot(
    data_original["V1"], data_original["Id(M1)"],
    "-", label="LTspice - Original"
)

plt.plot(
    data_no_ua_ub["V1"], data_no_ua_ub["Id(M1)"],
    "-", label="LTspice - UA = UB = 0"
)

plt.plot(
    data_100vsat["V1"], data_100vsat["Id(M1)"],
    "-", label="LTspice - VSAT x 100"
)

# TCAD curves: dashed lines with markers
plt.plot(
    tcad_original["VG"], tcad_original["ID"],
    "--o", markersize=3, label="TCAD - Original"
)

plt.plot(
    tcad_no_enormal["VG"], tcad_no_enormal["ID"],
    "--s", markersize=3, label="TCAD - No Enormal"
)

plt.plot(
    tcad_no_hfs["VG"], tcad_no_hfs["ID"],
    "--^", markersize=3, label="TCAD - No HFS"
)

# Graph formatting
plt.xlim(0, 1.1)
plt.xticks(np.arange(0, 1.11, 0.1))
plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S4: LTspice vs TCAD ID-VG Comparison")

plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
