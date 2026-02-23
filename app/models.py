from sqlalchemy import Column, Integer, String, Date, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class Citizen(Base):
    __tablename__ = "citizens"

    id = Column(Integer, primary_key=True)
    full_name = Column(String)
    national_id = Column(String, unique=True)
    date_of_birth = Column(Date)

class CriminalRecord(Base):
    __tablename__ = "criminal_records"

    id = Column(Integer, primary_key=True)
    citizen_id = Column(Integer, ForeignKey("citizens.id"))
    offense = Column(String)
    severity = Column(String)

class Certificate(Base):
    __tablename__ = "certificates"

    id = Column(Integer, primary_key=True)
    citizen_id = Column(Integer)
    status = Column(String)
    verification_code = Column(String, unique=True)
    issued_at = Column(DateTime, default=datetime.utcnow)