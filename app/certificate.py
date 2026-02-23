from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os

def generate_certificate_pdf(certificate, citizen):
    filename = f"certificates/generated/{certificate.verification_code}.pdf"
    os.makedirs("certificates/generated", exist_ok=True)

    c = canvas.Canvas(filename, pagesize=A4)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(100, 800, "Criminal Record Certificate")

    c.setFont("Helvetica", 12)
    c.drawString(100, 760, f"Name: {citizen.full_name}")
    c.drawString(100, 740, f"National ID: {citizen.national_id}")
    c.drawString(100, 720, f"Status: {certificate.status}")
    c.drawString(100, 700, f"Verification Code: {certificate.verification_code}")

    c.drawString(100, 660, "This certificate is generated from simulated data.")
    c.save()

    return filename