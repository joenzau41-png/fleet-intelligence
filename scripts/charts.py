import pandas as pd
import matplotlib.pyplot as plt

report = pd.read_csv("data/vehicle_report.csv")

# column, title, label, problem car, file name
charts = [
    ("avg_idle", "V03 idles far more than the rest",
     "Average idle minutes per day", "V03", "idle.png"),
    ("speeding_days", "V05 is the only car over 90 km/h",
     "Days above 90 km/h", "V05", "speeding.png"),
    ("km_per_litre", "V07 uses more fuel per km",
     "Kilometres per litre", "V07", "fuel.png"),
]

for column, title, label, problem, filename in charts:
    colors = ["red" if car == problem else "gray" for car in report["vehicle_id"]]

    plt.figure(figsize=(8, 5))
    plt.bar(report["vehicle_id"], report[column], color=colors)
    plt.title(title)
    plt.xlabel("Vehicle")
    plt.ylabel(label)
    plt.tight_layout()
    plt.savefig(f"charts/{filename}")
    plt.close()
    print("Saved", filename)