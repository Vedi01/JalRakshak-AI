import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.metrics import classification_report
import matplotlib.pyplot as plt
import joblib

# Load dataset
df = pd.read_csv("water_data.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Extract time-based features
df["hour"] = df["timestamp"].dt.hour
df["hour_sin"] = np.sin(2 * np.pi * df["hour"] / 24)
df["hour_cos"] = np.cos(2 * np.pi * df["hour"] / 24)

features = ["flow_lpm", "hour_sin", "hour_cos"]

# Separate training and testing data
train = df[df["timestamp"].dt.day <= 7]
test = df[df["timestamp"].dt.day > 7].copy()

# Train on simulated normal readings
normal_train = train[train["simulated_leak"] == 0]

model = IsolationForest(
    n_estimators=100,
    contamination=0.03,
    random_state=42
)

model.fit(normal_train[features])

# Detect anomalies
test["anomaly"] = model.predict(test[features])
test["suspected_leak"] = (test["anomaly"] == -1).astype(int)

# Evaluate model
print("\nJALRAKSHAK AI - TEST RESULTS")
print("Total test readings:", len(test))
print("Suspected anomalies:", test["suspected_leak"].sum())

print(classification_report(
    test["simulated_leak"],
    test["suspected_leak"],
    zero_division=0
))

# Save model and results
joblib.dump(model, "jalrakshak_model.pkl")
test.to_csv("detection_results.csv", index=False)

# Visualize results
anomalies = test[test["suspected_leak"] == 1]

plt.figure(figsize=(14, 6))
plt.plot(
    test["timestamp"],
    test["flow_lpm"],
    color="teal",
    alpha=0.6,
    label="Water consumption"
)

plt.scatter(
    anomalies["timestamp"],
    anomalies["flow_lpm"],
    color="red",
    s=10,
    label="Suspected anomalies"
)

plt.title("JalRakshak AI - Water Anomaly Detection")
plt.xlabel("Time")
plt.ylabel("Water flow (L/min)")
plt.legend()
plt.tight_layout()
plt.savefig("leak_detection_graph.png", dpi=150)
plt.show()