from sqlalchemy import Column, Integer, String, Text, Float, Date, DateTime, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class NGO(Base):
    __tablename__ = "ngos"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, index=True)
    email = Column(String(255), unique=True, index=True)
    phone = Column(String(50))
    description = Column(Text)
    address = Column(String(255))
    password = Column(String(255))
    is_verified = Column(Boolean, default=False)
    certificate_id = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Volunteer(Base):
    __tablename__ = "volunteers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), index=True)
    email = Column(String(255), unique=True, index=True)
    phone = Column(String(50))
    age = Column(Integer)
    skills = Column(String(512))  # JSON or comma-separated
    availability_hours = Column(Integer)
    password = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)

class Campaign(Base):
    __tablename__ = "campaigns"
    id = Column(Integer, primary_key=True, index=True)
    ngo_id = Column(Integer, ForeignKey("ngos.id"))
    title = Column(String(255), index=True)
    description = Column(Text)
    skills_required = Column(String(512))  # JSON or comma-separated
    volunteers_needed = Column(Integer)
    deadline = Column(Date)
    budget = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)

class Donation(Base):
    __tablename__ = "donations"
    id = Column(Integer, primary_key=True, index=True)
    campaign_id = Column(Integer, ForeignKey("campaigns.id"))
    donor_name = Column(String(255))
    amount = Column(Float)
    donation_date = Column(DateTime, default=datetime.utcnow)

class VolunteerCampaignMatch(Base):
    __tablename__ = "volunteer_campaign_matches"
    id = Column(Integer, primary_key=True, index=True)
    volunteer_id = Column(Integer, ForeignKey("volunteers.id"))
    campaign_id = Column(Integer, ForeignKey("campaigns.id"))
    match_score = Column(Float)
    status = Column(String(50), default="matched")  # matched, joined, completed
