import csv
import os

def export_to_csv(data, filename="prospects.csv"):
    file_exists = os.path.isfile(filename)

    keys = data[0].keys()

    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=keys)

        if not file_exists:
            writer.writeheader()

        writer.writerows(data)

    print(f"Saved {len(data)} new prospects to {filename}")