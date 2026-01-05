from fastapi import APIRouter, HTTPException, status
from ..schemas import ContactInquiry

router = APIRouter(prefix="/api/contact", tags=["contact"])

@router.post("/transmit", status_code=status.HTTP_200_OK)
async def submit_contact_form(inquiry: ContactInquiry):
    """
    Handles the contact form submission from the frontend.
    """
    # Logic to send email or save to database would go here
    # For now, we simulate a successful transmission
    print(f"Received inquiry from {inquiry.name}: {inquiry.message}")
    
    return {
        "success": True,
        "message": "Inquiry transmitted successfully. Our concierges will respond within 24 hours."
    }