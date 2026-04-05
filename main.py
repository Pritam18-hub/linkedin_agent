from generator import generate_prospects
from csv_export import export_to_csv
from agent import generate_messages
from filter import load_existing_links, filter_new_prospects

def main():
    print("🔗 LinkedIn Prospect Generator (Smart Version)\n")

    role = input("Enter role (Software Engineer / Product Manager): ").strip()
    location = input("Enter location (e.g., Bangalore): ").strip()

    print("\nGenerating prospects...\n")

    # Step 1: Generate 100 prospects
    prospects = generate_prospects(role, location, 100)

    # Step 2: Load existing links
    existing_links = load_existing_links()

    # Step 3: Filter duplicates
    new_prospects = filter_new_prospects(prospects, existing_links)

    print(f"Total generated: {len(prospects)}")
    print(f"New unique prospects: {len(new_prospects)}\n")

    # Step 4: Show sample
    print("Sample prospects:\n")
    for p in new_prospects[:5]:
        print(p)

    # Step 5: Export to CSV
    if new_prospects:
        export_to_csv(new_prospects)
    else:
        print("No new prospects found (all duplicates)")

    # Step 6: Generate messages
    print("\nGenerating outreach messages...\n")
    messages = generate_messages(role)

    print("===== MESSAGES =====\n")
    print(messages)
    print("\n====================\n")


if __name__ == "__main__":
    main()