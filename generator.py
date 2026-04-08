import random
import urllib.parse


def generate_linkedin_link(query):
    base_url = "https://www.linkedin.com/search/results/people/?"
    return base_url + urllib.parse.urlencode({"keywords": query})


# ✅ IMPROVED: Role variations (SaaS-ready + valid structure)
def get_role_variations(input_role):
    input_role = input_role.lower().strip()

    role_map = {
        "associate product manager": [
            "Associate Product Manager",
            "Product Manager"
        ],
        "product manager": [
            "Product Manager",
            "Senior Product Manager",
            "Growth Product Manager",
            "Technical Product Manager"
        ],
        "senior product manager": [
            "Senior Product Manager",
            "Product Lead",
            "Technical Product Manager"
        ],
        "software engineer": [
            "Software Engineer",
            "Senior Software Engineer",
            "Backend Engineer",
            "Full Stack Engineer"
        ]
    }

    # ✅ SMART fallback (for ANY role like UI Designer, HR, etc.)
    if input_role not in role_map:
        base = input_role.title()

        return [
            base,
            f"Senior {base}",
            f"{base} Specialist",
            f"Lead {base}"
        ]

    return role_map[input_role]


def generate_prospects(role, location, count=100):
    prospects = []

    # Get role variations
    variations = get_role_variations(role)

    companies = [
        "Startup", "MNC", "Fintech", "SaaS",
        "EdTech", "AI", "Healthcare", "E-commerce"
    ]

    industries = [
        "Fintech", "SaaS", "AI", "Healthcare",
        "E-commerce", "EdTech", "Payments"
    ]

    for _ in range(count):
        variation = random.choice(variations)
        company = random.choice(companies)
        industry = random.choice(industries)

        # ✅ More diverse query (reduces duplication)
        query = f"{variation} {location} {industry} {company}"
        link = generate_linkedin_link(query)

        prospects.append({
            "search_query": query,
            "role": variation,
            "location": location,
            "industry": industry,
            "company_type": company,
            "linkedin_link": link,
            "status": "new"
        })

    return prospects