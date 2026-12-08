import pandas as pd

data = pd.read_csv("data/water_data.csv")
print("Rows and columns:", data.shape)
print("\nMissing values:")
print(data.isna().sum())
print("\nSmallest and largest values:")
print(data[["pipe_age", "pressure_bar", "flow_lps"]].agg(["min", "max"]))
print("\nAverages (0 = normal, 1 = leak):")
print(data.groupby("leak")[["pressure_bar", "flow_lps"]].mean().round(2))