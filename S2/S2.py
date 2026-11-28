
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read the LTspice data files
data_005 = pd.read_csv("S2_VDS_0.05V.txt", sep=r"\s+")
data_11 = pd.read_csv("S2_VDS_1.1V.txt", sep=r"\s+")


# --------------------------------------------------
# 1. Plot ID-VG on linear axes
# --------------------------------------------------

plt.figure(figsize=(9, 6))

plt.plot(data_005["V1"], data_005["Id(M1)"],
         label="VDS = 0.05 V")

plt.plot(data_11["V1"], data_11["Id(M1)"],
         label="VDS = 1.1 V")

plt.xlabel("Gate Voltage VGS (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S2: ID-VG Characteristics (Linear Scale)")
plt.xlim(0, 1.1)
plt.xticks(np.arange(0, 1.11, 0.1))
plt.grid()
plt.legend()
plt.show()


# --------------------------------------------------
# 2. Plot ID-VG on logarithmic axes
# --------------------------------------------------

plt.figure(figsize=(9, 6))

plt.semilogy(data_005["V1"], data_005["Id(M1)"],
             label="VDS = 0.05 V")

plt.semilogy(data_11["V1"], data_11["Id(M1)"],
             label="VDS = 1.1 V")

plt.xlabel("Gate Voltage VGS (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("S2: ID-VG Characteristics (Log Scale)")
plt.xlim(0, 1.1)
plt.xticks(np.arange(0, 1.11, 0.1))
plt.grid(True, which="both")
plt.legend()
plt.show()


# --------------------------------------------------
# 3. Function to calculate VTH using the maximum-gm method
# --------------------------------------------------

def calculate_vth_lin(data):
    VGS = data["V1"].to_numpy()
    ID = data["Id(M1)"].to_numpy()

    # Calculate transconductance gm = dID/dVGS
    gm = np.gradient(ID, VGS)

    # Find the point where gm is maximum
    max_index = np.argmax(gm)

    # Select 5 points before and after the maximum-gm point
    start = max(0, max_index - 5)
    end = min(len(VGS), max_index + 6)

    # Fit a straight line to these points
    m, b = np.polyfit(VGS[start:end], ID[start:end], 1)

    # Find the VGS-axis intercept
    VTH = -b / m

    return VTH


VTH_lin_005 = calculate_vth_lin(data_005)
VTH_lin_11 = calculate_vth_lin(data_11)

print("\n--- Threshold Voltage (Maximum-gm Method) ---")
print(f"VTH,lin at VDS = 0.05 V = {VTH_lin_005:.4f} V")
print(f"VTH,lin at VDS = 1.1 V  = {VTH_lin_11:.4f} V")


# --------------------------------------------------
# 4. Function to calculate subthreshold swing (SS)
# --------------------------------------------------

def calculate_ss(data, VTH):
    VGS = data["V1"].to_numpy()
    ID = data["Id(M1)"].to_numpy()

    # Keep positive currents below the threshold voltage
    mask = (ID > 0) & (VGS < VTH)

    VGS_sub = VGS[mask]
    ID_sub = ID[mask]

    # Calculate log10(ID)
    log_ID = np.log10(ID_sub)

    # Calculate d(log10(ID))/dVGS
    slope = np.gradient(log_ID, VGS_sub)

    # Find the maximum slope
    max_index = np.argmax(slope)

    # Fit a straight line around that point
    start = max(0, max_index - 5)
    end = min(len(VGS_sub), max_index + 6)

    m, b = np.polyfit(
        VGS_sub[start:end],
        log_ID[start:end],
        1
    )

    # SS = 1/m in V/decade; multiply by 1000 for mV/decade
    SS = 1000 / m

    return SS


SS_005 = calculate_ss(data_005, VTH_lin_005)
SS_11 = calculate_ss(data_11, VTH_lin_11)

print("\n--- Subthreshold Swing ---")
print(f"SS at VDS = 0.05 V = {SS_005:.2f} mV/dec")
print(f"SS at VDS = 1.1 V  = {SS_11:.2f} mV/dec")


# --------------------------------------------------
# 5. Constant-current threshold voltage
# --------------------------------------------------

# Reference current = 100 nA x W/L
# W = 1 um, L = 65 nm
I_threshold = 100e-9 * (1e-6 / 65e-9)

VTH_cc_005 = np.interp(
    I_threshold,
    data_005["Id(M1)"],
    data_005["V1"]
)

VTH_cc_11 = np.interp(
    I_threshold,
    data_11["Id(M1)"],
    data_11["V1"]
)

print("\n--- Constant-Current Threshold Voltage ---")
print(f"Reference current = {I_threshold:.6e} A")
print(f"VTH,cc at VDS = 0.05 V = {VTH_cc_005:.4f} V")
print(f"VTH,cc at VDS = 1.1 V  = {VTH_cc_11:.4f} V")


# --------------------------------------------------
# 6. Calculate DIBL
# --------------------------------------------------

DIBL = ((VTH_cc_005 - VTH_cc_11) / (1.1 - 0.05)) * 1000

print("\n--- DIBL ---")
print(f"DIBL = {DIBL:.2f} mV/V")


# --------------------------------------------------
# 7. Calculate ON and OFF currents at both drain voltages
# --------------------------------------------------

# At VGS = 1.1 V, the last row gives ION
# At VGS = 0 V, the first row gives IOFF

ION_005 = data_005["Id(M1)"].iloc[-1]
IOFF_005 = data_005["Id(M1)"].iloc[0]

ION_11 = data_11["Id(M1)"].iloc[-1]
IOFF_11 = data_11["Id(M1)"].iloc[0]

print("\n--- ON and OFF Currents ---")

print("\nAt VDS = 0.05 V:")
print(f"ION  = {ION_005:.6e} A = {ION_005 * 1e3:.6f} mA")
print(f"IOFF = {IOFF_005:.6e} A = {IOFF_005 * 1e9:.6f} nA")

print("\nAt VDS = 1.1 V:")
print(f"ION  = {ION_11:.6e} A = {ION_11 * 1e3:.6f} mA")
print(f"IOFF = {IOFF_11:.6e} A = {IOFF_11 * 1e9:.6f} nA")
