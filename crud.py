from database import SessionLocal
from models import Prospect


# -------------------------------------------------------
# ✅ SAVE PROSPECTS (WITH DEDUPLICATION + USER SUPPORT)
# -------------------------------------------------------
def save_prospects(prospects, user_email):
    db = SessionLocal()

    # Get existing links ONLY for this user
    existing_links = {
        p.linkedin_link
        for p in db.query(Prospect)
        .filter(Prospect.user_email == user_email)
        .all()
    }

    new_count = 0

    for p in prospects:

        # Skip duplicates for this user
        if p["linkedin_link"] in existing_links:
            continue

        db_prospect = Prospect(
            user_email=user_email,  # 🔥 NEW

            search_query=p["search_query"],
            role=p["role"],
            location=p["location"],
            industry=p.get("industry", ""),
            company_type=p["company_type"],
            linkedin_link=p["linkedin_link"],
            status=p.get("status", "new"),
            score=p.get("score", 0)
        )

        db.add(db_prospect)
        new_count += 1

    db.commit()
    db.close()

    print(f"✅ Saved {new_count} new prospects for {user_email}")


# -------------------------------------------------------
# ✅ GET PROSPECTS (USER-SPECIFIC)
# -------------------------------------------------------
def get_prospects(user_email):
    db = SessionLocal()

    data = db.query(Prospect)\
        .filter(Prospect.user_email == user_email)\
        .all()

    db.close()
    return data


# -------------------------------------------------------
# ✅ UPDATE STATUS (USER-SPECIFIC)
# -------------------------------------------------------
def update_status(prospect_id, new_status, user_email):
    db = SessionLocal()

    prospect = db.query(Prospect).filter(
        Prospect.id == prospect_id,
        Prospect.user_email == user_email
    ).first()

    if prospect:
        prospect.status = new_status
        db.commit()
        print(f"✅ Updated prospect {prospect_id} → {new_status}")
    else:
        print(f"❌ Prospect not found or unauthorized")

    db.close()


# -------------------------------------------------------
# 🔥 BONUS: GET FILTERED PROSPECTS (USER + STATUS)
# -------------------------------------------------------
def get_prospects_by_status(status, user_email):
    db = SessionLocal()

    data = db.query(Prospect)\
        .filter(
            Prospect.status == status,
            Prospect.user_email == user_email
        ).all()

    db.close()
    return data


# -------------------------------------------------------
# 🔥 BONUS: DELETE ALL (USER-SPECIFIC RESET)
# -------------------------------------------------------
def delete_all_prospects(user_email):
    db = SessionLocal()

    db.query(Prospect)\
        .filter(Prospect.user_email == user_email)\
        .delete()

    db.commit()
    db.close()

    print(f"🗑️ All prospects deleted for {user_email}")