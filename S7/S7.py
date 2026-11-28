import pandas as pd
import matplotlib.pyplot as plt

# Read the data
data = pd.read_csv("S7.txt", sep=r"\s+")

# Calculate Vout/Vin (avoid division by zero)
data["Vout_Vin"] = data["Vout"] / data["Vin"].replace(0, float("nan"))

# Calculate Vout/Vin
data["Vout_Vin"] = data["Vout"] / data["Vin"]

# Plot 1: Vout vs Vin
plt.figure(figsize=(8, 6))
plt.plot(data["Vin"], data["Vout"])

plt.xlabel("Vin (V)")
plt.ylabel("Vout (V)")
plt.title("S7: Vout vs Vin")
plt.grid(True)
plt.show()

# Plot 2: Vout/Vin vs Vin
plt.figure(figsize=(8, 6))
plt.plot(data["Vin"], data["Vout_Vin"])

plt.xlabel("Vin (V)")
plt.ylabel("Vout / Vin")
plt.title("S7: Vout/Vin vs Vin")
plt.grid(True)
plt.show()