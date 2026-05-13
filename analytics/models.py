from sqlalchemy import create_engine, Column, String, Float, Integer, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

Base = declarative_base()

class Campaign(Base):
    __tablename__ = "campaigns"
    id = Column(String, primary_key=True)
    target_url = Column(String)
    auth_token = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class BehaviorEvent(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True, autoincrement=True)
    campaign_id = Column(String)
    event_type = Column(String)
    data = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)

class CapturedSubmission(Base):
    __tablename__ = "submissions"
    id = Column(Integer, primary_key=True, autoincrement=True)
    campaign_id = Column(String)
    form_data = Column(String)
    ip_address = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)

def init_db(db_url="sqlite:///veilith.db"):
    engine = create_engine(db_url)
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine)
