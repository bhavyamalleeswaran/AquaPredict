"""Create simulated hourly sensor data for city water pipes."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)          # same "random" data on every run
hours = pd.date_range("2026-01-01", periods=90 * 24, freq="h")
tables = []

for number in range(1, 21):              # 20 pipes
    n = len(hours)
    age = int(rng.integers(1, 41))       # years
    material = str(rng.choice(["PVC", "Steel", "Cast Iron"]))

    # People use more water in the morning and evening
    hour = hours.hour.to_numpy()
    busy = np.isin(hour, [6, 7, 8, 9, 18, 19, 20, 21])
    night = hour <= 4
    flow = 10 + 5 * busy - 4 * night + rng.normal(0, 1, n)
    pressure = 4.0 - 0.3 * busy + 0.2 * night + rng.normal(0, 0.15, n)

    # Add leaks: older pipes get more of them
    leak = np.zeros(n, dtype=int)
    for _ in range(1 + age // 10):
        start = int(rng.integers(0, n - 72))
        length = int(rng.integers(12, 72))   # lasts 12 to 71 hours
        leak[start:start + length] = 1

    # A leak lowers pressure and raises flow
    pressure = pressure - leak * rng.uniform(0.3, 0.8)
    flow = flow + leak * rng.uniform(1.5, 4.0)

    tables.append(pd.DataFrame({
        "timestamp": hours,
        "pipe_id": f"P{number:02d}",
        "zone": f"Zone {(number - 1) % 4 + 1}",
        "material": material,
        "pipe_age": age,
        "pressure_bar": pressure.round(2),
        "flow_lps": flow.round(2),
        "leak": leak,
    }))

data = pd.concat(tables, ignore_index=True)

# Real sensors sometimes fail, so blank out 1% of pressure readings
missing = rng.choice(len(data), size=len(data) // 100, replace=False)
data.loc[missing, "pressure_bar"] = np.nan

data.to_csv("data/water_data.csv", index=False)
print("Rows:", len(data))
print("Leak percentage:", round(data["leak"].mean() * 100, 1))
print(data.head())
