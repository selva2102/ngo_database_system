from sqlalchemy.orm import Session
from . import models
from utils.security import hash_password

# NGO CRUD Operations

def create_ngo(db: Session, name: str, email: str, phone: str, description: str, address: str, password: str):
    hashed_password = hash_password(password)
    db_ngo = models.NGO(
        name=name,
        email=email,
        phone=phone,
        description=description,
        address=address,
        password=hashed_password
    )
    db.add(db_ngo)
    db.commit()
    db.refresh(db_ngo)
    return db_ngo

def get_ngos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.NGO).offset(skip).limit(limit).all()

def get_ngo_by_id(db: Session, ngo_id: int):
    return db.query(models.NGO).filter(models.NGO.id == ngo_id).first()

def get_ngo_by_email(db: Session, email: str):
    return db.query(models.NGO).filter(models.NGO.email == email).first()

# Volunteer CRUD Operations

def create_volunteer(db: Session, name: str, email: str, phone: str, age: int, skills: str, availability_hours: int, password: str):
    hashed_password = hash_password(password)
    db_volunteer = models.Volunteer(
        name=name,
        email=email,
        phone=phone,
        age=age,
        skills=skills,
        availability_hours=availability_hours,
        password=hashed_password
    )
    db.add(db_volunteer)
    db.commit()
    db.refresh(db_volunteer)
    return db_volunteer

def get_volunteers(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Volunteer).offset(skip).limit(limit).all()

def get_volunteer_by_id(db: Session, volunteer_id: int):
    return db.query(models.Volunteer).filter(models.Volunteer.id == volunteer_id).first()

# Campaign CRUD Operations

def create_campaign(db: Session, ngo_id: int, title: str, description: str, skills_required: str, volunteers_needed: int, deadline, budget: float):
    db_campaign = models.Campaign(
        ngo_id=ngo_id,
        title=title,
        description=description,
        skills_required=skills_required,
        volunteers_needed=volunteers_needed,
        deadline=deadline,
        budget=budget
    )
    db.add(db_campaign)
    db.commit()
    db.refresh(db_campaign)
    return db_campaign

def get_campaigns(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Campaign).offset(skip).limit(limit).all()

def get_campaign_by_id(db: Session, campaign_id: int):
    return db.query(models.Campaign).filter(models.Campaign.id == campaign_id).first()

# Donation CRUD Operations

def create_donation(db: Session, campaign_id: int, donor_name: str, amount: float):
    db_donation = models.Donation(
        campaign_id=campaign_id,
        donor_name=donor_name,
        amount=amount
    )
    db.add(db_donation)
    db.commit()
    db.refresh(db_donation)
    return db_donation

def get_donations_for_campaign(db: Session, campaign_id: int):
    return db.query(models.Donation).filter(models.Donation.campaign_id == campaign_id).all()

# Match CRUD Operations

def create_match(db: Session, volunteer_id: int, campaign_id: int, match_score: float):
    db_match = models.VolunteerCampaignMatch(
        volunteer_id=volunteer_id,
        campaign_id=campaign_id,
        match_score=match_score
    )
    db.add(db_match)
    db.commit()
    db.refresh(db_match)
    return db_match
