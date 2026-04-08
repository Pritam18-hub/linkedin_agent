from sqlalchemy import Column, Integer, String
from database import Base


class Prospect(Base):
    __tablename__ = "prospects"

    id = Column(Integer, primary_key=True, index=True)

    user_email = Column(String, index=True)  # ✅ NEW FIELD

    search_query = Column(String)
    role = Column(String)
    location = Column(String)
    industry = Column(String)
    company_type = Column(String)
    linkedin_link = Column(String)

    status = Column(String, default="new")
    score = Column(Integer)