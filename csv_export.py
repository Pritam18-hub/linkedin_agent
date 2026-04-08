import csv
import os
from datetime import datetime


def export_to_csv(data, base_filename="prospects"):
    if not data:
        print("No data to export.")
        return

    # Generate timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    filename = f"{base_filename}_{timestamp}.csv"

    keys = data[0].keys()

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)

    full_path = os.path.abspath(filename)

    print(f"\n✅ CSV saved at: {full_path}\n")