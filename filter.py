import csv

def load_existing_links(filename="prospects.csv"):
    existing_links = set()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                existing_links.add(row["linkedin_link"])
    except FileNotFoundError:
        pass

    return existing_links


def filter_new_prospects(prospects, existing_links):
    return [
        p for p in prospects
        if p["linkedin_link"] not in existing_links
    ]