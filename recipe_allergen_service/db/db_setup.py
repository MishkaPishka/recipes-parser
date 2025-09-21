# db_setup.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

def get_engine(db_url="sqlite:///allergens.db"):
    return create_engine(db_url, echo=False)

def get_session(engine):
    Session = sessionmaker(bind=engine)
    return Session()

def init_db(engine):
    Base.metadata.create_all(engine)


# Initialize database and session
def init_db_and_session(db_url="sqlite:///allergens.db"):
    engine = get_engine(db_url)
    session_local = get_session(engine)
    init_db(engine)
    return session_local
