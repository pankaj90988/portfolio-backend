from pydantic import BaseModel, Field,EmailStr
from datetime import datetime,timezone

# ===================
#STRUCTURE OF USERDATA (message) WHICH WILL BE SAVED IN DB
class ContactModel(BaseModel):
    name:str
    email:EmailStr
    message:str
    created_at:datetime = Field(default_factory=lambda:datetime.now(timezone.utc))