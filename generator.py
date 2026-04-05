import random
import urllib.parse


def generate_linkedin_link(query):
    base_url = "https://www.linkedin.com/search/results/people/?"
    return base_url + urllib.parse.urlencode({"keywords": query})


def generate_prospects(role, location, count=100):
    prospects = []

    variations = [
        role,
        f"Senior {role}",
        f"Associate {role}",
        f"{role} Fintech",
        f"{role} Startup",
        f"{role} SaaS"
    ]

    companies = ["Startup", "MNC", "Fintech", "SaaS", "EdTech"]

    for _ in range(count):
        variation = random.choice(variations)
        company = random.choice(companies)

        query = f"{variation} {location} {company}"
        link = generate_linkedin_link(query)

        prospects.append({
            "search_query": query,
            "role": variation,
            "location": location,
            "company_type": company,
            "linkedin_link": link,
            "status": "new"
        })

    return prospects