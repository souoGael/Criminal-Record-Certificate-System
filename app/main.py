from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import engine, SessionLocal
from .models import Base, Citizen, Certificate
from .crud import request_certificate
from .certificate import generate_certificate_pdf

app = FastAPI(title="Criminal Record Certificate System")

# Create tables
Base.metadata.create_all(bind=engine)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/certificate/request")
def request_criminal_certificate(
    national_id: str,
    db: Session = Depends(get_db)
):
    cert = request_certificate(db, national_id)

    if not cert:
        return {"error": "Citizen not found"}

    citizen = (
        db.query(Citizen)
        .filter(Citizen.id == cert.citizen_id)
        .first()
    )

    pdf_path = generate_certificate_pdf(cert, citizen)

    return {
        "certificate_id": cert.id,
        "status": cert.status,
        "pdf": pdf_path,
        "verification_code": cert.verification_code
    }


@app.get("/certificate/verify/{code}")
def verify_certificate(code: str, db: Session = Depends(get_db)):
    cert = (
        db.query(Certificate)
        .filter(Certificate.verification_code == code)
        .first()
    )

    if not cert:
        return {"valid": False}

    return {
        "valid": True,
        "status": cert.status,
        "issued_at": cert.issued_at
    }