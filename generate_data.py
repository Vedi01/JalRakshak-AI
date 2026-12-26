import csv
import random
from datetime import datetime, timedelta

random.seed(42)

start = datetime(2026, 1, 1)

with open("water_data.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "timestamp",
        "flow_lpm",
        "simulated_leak"
    ])

    for i in range(14 * 24 * 60):
        timestamp = start + timedelta(minutes=i)
        hour = timestamp.hour

        if 6 <= hour < 10:
            flow = random.uniform(3, 12)
        elif 18 <= hour < 22:
            flow = random.uniform(2, 10)
        elif 0 <= hour < 5:
            flow = random.uniform(0, 0.2)
        else:
            flow = random.uniform(0, 4)

        # Simulate continuous nighttime leakage
        leak = timestamp.day in [5, 10] and hour < 5

        if leak:
            flow += random.uniform(2, 4)

        writer.writerow([
            timestamp.isoformat(),
            round(flow, 2),
            int(leak)
        ])

print("Dataset generated: water_data.csv")
