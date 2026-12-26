import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import joblib

from sklearn.ensemble import IsolationForest
from sklearn.metrics import classification_report, confusion_matrix

# Load dataset
df = pd.read_csv("water_data.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])
df = df.sort_values("timestamp").reset_index(drop=True)

df["hour"] = df["timestamp"].dt.hour

# Training period
train_mask = df["timestamp"].dt.day <= 7
normal_mask = train_mask & (df["simulated_leak"] == 0)

# Learn expected hourly consumption
baseline = df.loc[normal_mask].groupby("hour")["flow_lpm"].median()

df["expected_flow"] = df["hour"].map(baseline)

# Feature engineering
df["deviation"] = df["flow_lpm"] - df["expected_flow"]

df["rolling_mean"] = df["flow_lpm"].rolling(
    15, min_periods=1
).mean()

df["rolling_deviation"] = df["deviation"].rolling(
    15, min_periods=1
).mean()

df["continuous_flow"] = (
    (df["flow_lpm"] > 0.5)
    .astype(int)
    .rolling(15, min_periods=1)
    .sum()
)

df["night"] = (df["hour"] < 5).astype(int)

features = [
    "flow_lpm",
    "deviation",
    "rolling_mean",
    "rolling_deviation",
    "continuous_flow",
    "night"
]

train = df.loc[normal_mask].copy()
test = df.loc[~train_mask].copy()

# Train improved Isolation Forest
model = IsolationForest(
    n_estimators=200,
    contamination=0.01,
    random_state=42
)

model.fit(train[features])

test["anomaly"] = model.predict(test[features])

# Combine AI with sustained nighttime flow rule
test["suspected_leak"] = (
    (test["night"] == 1) &
    (test["continuous_flow"] >= 10) &
    (
        (test["anomaly"] == -1) |
        (test["rolling_deviation"] > 1)
    )
).astype(int)

# Evaluation
print("\nJALRAKSHAK AI - VERSION 2")
print("Total readings:", len(test))
print("Suspected leaks:", test["suspected_leak"].sum())

print("\nPerformance Report:")
print(classification_report(
    test["simulated_leak"],
    test["suspected_leak"],
    zero_division=0
))

print("\nConfusion Matrix:")
print(confusion_matrix(
    test["simulated_leak"],
    test["suspected_leak"]
))

# Save model and baseline
joblib.dump({
    "model": model,
    "baseline": baseline,
    "features": features
}, "jalrakshak_model_v2.pkl")

test.to_csv("detection_results_v2.csv", index=False)

# Plot results
alerts = test[test["suspected_leak"] == 1]

plt.figure(figsize=(14, 6))

plt.plot(
    test["timestamp"],
    test["flow_lpm"],
    color="teal",
    alpha=0.6,
    label="Water consumption"
)

plt.scatter(
    alerts["timestamp"],
    alerts["flow_lpm"],
    color="red",
    s=12,
    label="Suspected leaks"
)

plt.title("JalRakshak AI V2 - Leak Detection")
plt.xlabel("Time")
plt.ylabel("Water flow (L/min)")
plt.legend()
plt.tight_layout()

plt.savefig("leak_detection_v2.png", dpi=150)
plt.show()
