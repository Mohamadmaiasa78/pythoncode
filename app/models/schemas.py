from pydantic import BaseModel, EmailStr

class NewsletterSubscription(BaseModel):
    email: EmailStr

class SubscriptionResponse(BaseModel):
    message: str
    status: str
