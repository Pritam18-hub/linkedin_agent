def score_prospect(prospect, target_role, target_location):
    score = 0

    role = prospect["role"].lower()
    company = prospect["company_type"].lower()
    location = prospect["location"].lower()

    # Role match
    if target_role.lower() in role:
        score += 30

    # Senior roles
    if "senior" in role or "lead" in role:
        score += 20

    # Associate roles
    if "associate" in role:
        score += 10

    # Company preference
    if company in ["startup", "fintech", "saas"]:
        score += 20

    # Location match
    if target_location.lower() in location:
        score += 20

    return score


def rank_prospects(prospects, role, location):
    for p in prospects:
        p["score"] = score_prospect(p, role, location)

    return sorted(prospects, key=lambda x: x["score"], reverse=True)