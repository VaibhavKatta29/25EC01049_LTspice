import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data_03 = pd.read_csv("S3_VGS_0.3V.txt", sep=r"\s+")
data_06 = pd.read_csv("S3_VGS_0.6V.txt", sep=r"\s+")
data_09 = pd.read_csv("S3_VGS_0.9V.txt", sep=r"\s+")
data_15 = pd.read_csv("S3_VGS_1.5V.txt", sep=r"\s+")

# print(data_03.head())
# print(data_06.head())
# print(data_09.head())
# print(data_15.head())

# Plot the linear graph
plt.figure(figsize=(8, 5))

plt.plot(data_03["V2"], data_03["Id(M1)"],
         label="VGS = 0.3 V")

plt.plot(data_06["V2"], data_06["Id(M1)"],
         label="VGS = 0.6 V")

plt.plot(data_09["V2"], data_09["Id(M1)"],
         label="VGS = 0.9 V")

plt.plot(data_15["V2"], data_15["Id(M1)"],
         label="VGS = 1.5 V")

plt.xlabel("Drain-Source Voltage VDS (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("ID - VD graph (Linear)")
plt.legend()
plt.grid(True)
plt.show()

# Plotting output conductance with VDS
datasets = [
    (data_03, "VGS = 0.3 V"),
    (data_06, "VGS = 0.6 V"),
    (data_09, "VGS = 0.9 V"),
    (data_15, "VGS = 1.5 V")
]

plt.figure(figsize=(8, 5))

for data, label in datasets:
    VDS = data["V2"].to_numpy()
    ID = data["Id(M1)"].to_numpy()

    gds = np.gradient(ID, VDS)

    plt.plot(VDS, gds, label=label)

plt.xlabel("VDS (V)")
plt.ylabel("Output Conductance gds (S)")
plt.title("Output Conductance vs VDS")
plt.legend()
plt.grid(True)
plt.show()


# Calculating output conductance (gds) and output resistance (ro)

# VGS = 0.3 V
VDS_03 = data_03["V2"].to_numpy()
ID_03 = data_03["Id(M1)"].to_numpy()
gds_03 = np.gradient(ID_03, VDS_03)
ro_03 = 1 / gds_03

index_03 = np.argmin(np.abs(VDS_03 - 0.3))
Vds_eval_03 = VDS_03[index_03]
gd_sat_03 = gds_03[index_03]
ro_sat_03 = ro_03[index_03]

# VGS = 0.6 V
VDS_06 = data_06["V2"].to_numpy()
ID_06 = data_06["Id(M1)"].to_numpy()
gds_06 = np.gradient(ID_06, VDS_06)
ro_06 = 1 / gds_06

index_06 = np.argmin(np.abs(VDS_06 - 0.6))
Vds_eval_06 = VDS_06[index_06]
gd_sat_06 = gds_06[index_06]
ro_sat_06 = ro_06[index_06]

# VGS = 0.9 V
VDS_09 = data_09["V2"].to_numpy()
ID_09 = data_09["Id(M1)"].to_numpy()
gds_09 = np.gradient(ID_09, VDS_09)
ro_09 = 1 / gds_09

index_09 = np.argmin(np.abs(VDS_09 - 0.9))
Vds_eval_09 = VDS_09[index_09]
gd_sat_09 = gds_09[index_09]
ro_sat_09 = ro_09[index_09]

# VGS = 1.5 V
VDS_15 = data_15["V2"].to_numpy()
ID_15 = data_15["Id(M1)"].to_numpy()
gds_15 = np.gradient(ID_15, VDS_15)
ro_15 = 1 / gds_15

index_15 = np.argmin(np.abs(VDS_15 - 1.5))
Vds_eval_15 = VDS_15[index_15]
gd_sat_15 = gds_15[index_15]
ro_sat_15 = ro_15[index_15]

print("\nOutput Conductance and Output Resistance")
print("-" * 55)

print(f"VGS = 0.3 V | VDS = {Vds_eval_03:.3f} V | "
      f"gd = {gd_sat_03:.6e} S | ro = {ro_sat_03:.6e} Ohm")

print(f"VGS = 0.6 V | VDS = {Vds_eval_06:.3f} V | "
      f"gd = {gd_sat_06:.6e} S | ro = {ro_sat_06:.6e} Ohm")

print(f"VGS = 0.9 V | VDS = {Vds_eval_09:.3f} V | "
      f"gd = {gd_sat_09:.6e} S | ro = {ro_sat_09:.6e} Ohm")

print(f"VGS = 1.5 V | VDS = {Vds_eval_15:.3f} V | "
      f"gd = {gd_sat_15:.6e} S | ro = {ro_sat_15:.6e} Ohm")

print("-" * 55)