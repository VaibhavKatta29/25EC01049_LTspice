import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data_no_ua_ub = pd.read_csv("S4_NO_UA_UB_VDS_0.05V.txt", sep=r"\s+")
data_100vsat = pd.read_csv("S4_100VSAT_VDS_0.05V.txt", sep=r"\s+")
data_005 = pd.read_csv("c:/Users/Vaibhav Katta/OneDrive/Documents/EDA LAB PROJECTS/LTSPICE_65NM/S2/S2_VDS_0.05V.txt", sep=r"\s+")

# print(data_005.head())
# print(data_11.head())

# Plot the linear graph
plt.figure(figsize=(8, 5))

plt.plot(data_no_ua_ub["V1"], data_no_ua_ub["Id(M1)"],
         label="UA = UB = 0")

plt.plot(data_100vsat["V1"], data_100vsat["Id(M1)"],
         label="VSATx100")

plt.plot(data_005["V1"], data_005["Id(M1)"],
         label="Original")

plt.xlabel("Gate-Source Voltage VGS (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("ID - VG graph (Linear) at VDS = 0.05V")
plt.legend()
plt.grid(True)
plt.show()

# Plotting the Logarithmic graph

plt.figure(figsize=(8, 5))

plt.semilogy(data_no_ua_ub["V1"], data_no_ua_ub["Id(M1)"],
             label="VDS = 0.05 V")

plt.semilogy(data_100vsat["V1"], data_100vsat["Id(M1)"],
             label="VDS = 1.1 V")

plt.semilogy(data_005["V1"], data_005["Id(M1)"],
             label="Original")

plt.xlabel("Gate-Source Voltage VGS (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("ID - VG graph (Logarithmic) at VDS = 0.05V")
plt.legend()
plt.grid(True, which="both")

plt.show()

## Determining Vth 

# Extract VTH and SS for UA = UB = 0 

VGS_no_ua_ub = data_no_ua_ub["V1"].to_numpy()
ID_no_ua_ub = data_no_ua_ub["Id(M1)"].to_numpy()

# 1. Threshold voltage using maximum-slope method
gm_no_ua_ub = np.gradient(ID_no_ua_ub, VGS_no_ua_ub)

max_index_no_ua_ub = np.argmax(gm_no_ua_ub)

start_no_ua_ub = max(0, max_index_no_ua_ub - 5)
end_no_ua_ub = min(len(VGS_no_ua_ub), max_index_no_ua_ub + 6)

m_no_ua_ub, b_no_ua_ub = np.polyfit(VGS_no_ua_ub[start_no_ua_ub:end_no_ua_ub], ID_no_ua_ub[start_no_ua_ub:end_no_ua_ub], 1)

VTH_no_ua_ub = -b_no_ua_ub / m_no_ua_ub

# 2. Subthreshold swing using logarithmic current
log_ID_no_ua_ub = np.log10(ID_no_ua_ub)

slope_no_ua_ub = np.gradient(log_ID_no_ua_ub, VGS_no_ua_ub)

# Consider only the subthreshold region below VTH
subthreshold_no_ua_ub = (VGS_no_ua_ub < VTH_no_ua_ub) & (ID_no_ua_ub > 0)

VGS_sub_no_ua_ub = VGS_no_ua_ub[subthreshold_no_ua_ub]
log_ID_sub_no_ua_ub = log_ID_no_ua_ub[subthreshold_no_ua_ub]

slope_sub_no_ua_ub = np.gradient(log_ID_sub_no_ua_ub, VGS_sub_no_ua_ub)

ss_index_no_ua_ub = np.argmax(slope_sub_no_ua_ub)

start_ss_no_ua_ub = max(0, ss_index_no_ua_ub - 5)
end_ss_no_ua_ub = min(len(VGS_sub_no_ua_ub), ss_index_no_ua_ub + 6)

m_ss_no_ua_ub, b_ss_no_ua_ub = np.polyfit(
    VGS_sub_no_ua_ub[start_ss_no_ua_ub:end_ss_no_ua_ub],
    log_ID_sub_no_ua_ub[start_ss_no_ua_ub:end_ss_no_ua_ub],
    1
)

SS_no_ua_ub= 1000 / m_ss_no_ua_ub



# Extract VTH and SS for VSATx100
VGS_100vsat = data_100vsat["V1"].to_numpy()
ID_100vsat = data_100vsat["Id(M1)"].to_numpy()

# 1. Threshold voltage using maximum-slope method
gm_100vsat = np.gradient(ID_100vsat, VGS_100vsat)

max_index_100vsat = np.argmax(gm_100vsat)

start_100vsat = max(0, max_index_100vsat - 5)
end_100vsat = min(len(VGS_100vsat), max_index_100vsat + 6)

m_100vsat, b_100vsat = np.polyfit(VGS_100vsat[start_100vsat:end_100vsat], ID_100vsat[start_100vsat:end_100vsat], 1)

VTH_100vsat = -b_100vsat / m_100vsat

# 2. Subthreshold swing using logarithmic current
log_ID_100vsat = np.log10(ID_100vsat)

slope = np.gradient(log_ID_100vsat, VGS_100vsat)

# Consider only the subthreshold region below VTH
subthreshold_100vsat = (VGS_100vsat < VTH_100vsat) & (ID_100vsat > 0)

VGS_sub_100vsat = VGS_100vsat[subthreshold_100vsat]
log_ID_sub_100vsat = log_ID_100vsat[subthreshold_100vsat]

slope_sub_100vsat = np.gradient(log_ID_sub_100vsat, VGS_sub_100vsat)

ss_index_100vsat = np.argmax(slope_sub_100vsat)

start_ss_100vsat = max(0, ss_index_100vsat - 5)
end_ss_100vsat = min(len(VGS_sub_100vsat), ss_index_100vsat + 6)

m_ss_100vsat, b_ss_100vsat = np.polyfit(
    VGS_sub_100vsat[start_ss_100vsat:end_ss_100vsat],
    log_ID_sub_100vsat[start_ss_100vsat:end_ss_100vsat],
    1
)

SS_100vsat = 1000 / m_ss_100vsat



print("For UA = UB = 0 at VDS = 0.05V")
print("Threshold Voltage VTH =", VTH_no_ua_ub, "V")
print("Subthreshold Swing SS =", SS_no_ua_ub, "mV/dec")

print("For VSATx100 at VDS = 0.05V")
print("Threshold Voltage VTH =", VTH_100vsat, "V")
print("Subthreshold Swing SS =", SS_100vsat, "mV/dec")

# ON and OFF currents for both datasets
print("\nFor UA = UB = 0 at VDS = 0.05V")
print("IOFF =", data_no_ua_ub["Id(M1)"].iloc[0], "A")
print("Current at maximum VGS =", data_no_ua_ub["Id(M1)"].iloc[-1], "A")

print("\nFor VSATx100 at VDS = 0.05V")
print("IOFF =", data_100vsat["Id(M1)"].iloc[0], "A")
print("Current at maximum VGS =", data_100vsat["Id(M1)"].iloc[-1], "A")