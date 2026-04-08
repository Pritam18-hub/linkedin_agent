from generator import generate_prospects
from csv_export import export_to_csv
from agent import generate_messages
from filter import load_existing_links, filter_new_prospects
from scorer import rank_prospects


def main():
    print("🔗 LinkedIn Prospect Generator (Smart Version)\n")

    role = input("Enter role (Software Engineer / Product Manager): ").strip()
    location = input("Enter location (e.g., Bangalore): ").strip()

    print("\nGenerating prospects...\n")

    # Step 1: Generate prospects
    prospects = generate_prospects(role, location, 100)

    # Step 2: Load existing links
    existing_links = load_existing_links()

    # Step 3: Filter duplicates
    new_prospects = filter_new_prospects(prospects, existing_links)

    # Step 4: Rank prospects
    ranked_prospects = rank_prospects(new_prospects, role, location)

    print(f"Total generated: {len(prospects)}")
    print(f"New unique prospects: {len(new_prospects)}\n")

    # Step 5: Show top ranked prospects
    if ranked_prospects:
        print("Top 5 Ranked Prospects:\n")
        for p in ranked_prospects[:5]:
            print(f"Query: {p['search_query']}")
            print(f"Score: {p['score']}")
            print(f"Link: {p['linkedin_link']}")
            print("-" * 50)
    else:
        print("No new prospects found.\n")

    # Step 6: Export ranked prospects
    if ranked_prospects:
        export_to_csv(ranked_prospects)
    else:
        print("Nothing to export.\n")

    # Step 7: Generate messages
    print("\nGenerating outreach messages...\n")
    messages = generate_messages(role)

    print("===== MESSAGES =====\n")
    print(messages)
    print("\n====================\n")


if __name__ == "__main__":
    main()