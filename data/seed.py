from faker import Faker
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Citizen, CriminalRecord
import random

fake = Faker()
db: Session = SessionLocal()

for _ in range(20):
    citizen = Citizen(
        full_name=fake.name(),
        national_id=fake.unique.ssn(),
        date_of_birth=fake.date_of_birth(minimum_age=18)
    )
    db.add(citizen)
    db.commit()

    if random.choice([True, False]):
        record = CriminalRecord(
            citizen_id=citizen.id,
            offense=random.choice(["Fraud", "Theft", "Cybercrime"]),
            severity=random.choice(["Misdemeanor", "Felony"])
        )
        db.add(record)
        db.commit()

db.close()