from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///db.sqlite3")
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True)
    company = Column(String)
    region = Column(String)
    plan = Column(String)
    nps = Column(Integer)
    usage = Column(Integer)
    tickets = Column(Integer)
    contract_days_left = Column(Integer)

Base.metadata.create_all(engine)
