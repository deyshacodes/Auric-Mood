# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base  # this is correct for SQLAlchemy 2.x

# For dev: SQLite file in the current directory
SQLALCHEMY_DATABASE_URL = "sqlite:///./aura.db"
# For Postgres later it might look like:
# "postgresql://user:password@host:port/dbname"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}  # needed for SQLite
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

print("DEBUG: database.py loaded. SessionLocal =", SessionLocal, "engine =", engine)
