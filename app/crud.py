from sqlalchemy.orm import Session
from .models import Citizen, CriminalRecord, Certificate
import uuid

def request_certificate(db: Session, national_id: str):
    citizen = db.query(Citizen).filter_by(national_id=national_id).first()
    if not citizen:
        return None

    has_record = db.query(CriminalRecord)\
        .filter_by(citizen_id=citizen.id).first()

    status = "HAS_RECORD" if has_record else "NO_RECORD"

    cert = Certificate(
        citizen_id=citizen.id,
        status=status,
        verification_code=str(uuid.uuid4())
    )

    db.add(cert)
    db.commit()
    db.refresh(cert)

    return cert