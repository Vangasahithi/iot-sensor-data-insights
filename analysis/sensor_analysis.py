import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/iot_sensor_data.csv")

# Basic information
print("Dataset shape:", df.shape)
print("\nMissing values:")
print(df.isnull().sum())

# Descriptive statistics
print("\nSummary statistics:")
print(df.describe())

# Temperature anomaly detection using IQR
Q1 = df["temperature_c"].quantile(0.25)
Q3 = df["temperature_c"].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

df["temperature_anomaly"] = (
    (df["temperature_c"] < lower_bound) |
    (df["temperature_c"] > upper_bound)
)

print("\nTemperature anomalies:",
      df["temperature_anomaly"].sum())

# Motion statistics
motion_rate = df["motion_detected"].mean() * 100
print(f"\nMotion detected in {motion_rate:.2f}% of readings.")

# Average sensor values
print("\nAverage sensor readings:")
print("Temperature:", round(df["temperature_c"].mean(), 2), "°C")
print("Humidity:", round(df["humidity_pct"].mean(), 2), "%")
print("Sound:", round(df["sound_db"].mean(), 2), "dB")
print("Battery:", round(df["battery_pct"].mean(), 2), "%")

# Temperature trend
plt.figure(figsize=(10, 5))
plt.plot(df["timestamp"], df["temperature_c"])
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.title("IoT Temperature Trend")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("temperature_trend.png", dpi=200)
plt.show()
