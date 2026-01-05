from fastapi import APIRouter, HTTPException, status
from app.models.schemas import NewsletterSubscription, SubscriptionResponse
import asyncio

router = APIRouter()

@router.post("/newsletter/subscribe", 
             response_model=SubscriptionResponse, 
             status_code=status.HTTP_201_CREATED)
async def subscribe_newsletter(data: NewsletterSubscription):
    """
    Handle newsletter subscription.
    Simulates the delay from the frontend logic.
    """
    # Simulate processing delay
    await asyncio.sleep(1.5)
    
    # In a real scenario, save to DB or send email here
    print(f"New subscriber: {data.email}")
    
    return SubscriptionResponse(
        status="success",
        message="Welcome to the selection. Confirmation sent."
    )
