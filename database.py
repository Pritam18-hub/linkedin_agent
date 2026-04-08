from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from models import Prospect

DATABASE_URL = "sqlite:///prospects.db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

# 🔥 AUTO CREATE TABLES (IMPORTANT FOR DEPLOYMENT)
Base.metadata.create_all(bind=engine)