from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()

class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String)
    tenure = Column(Integer)
    monthly_charges = Column(Float)
    prediction = Column(String)
    probability = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)