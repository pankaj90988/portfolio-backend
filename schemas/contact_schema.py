from pydantic import BaseModel, Field,EmailStr

# schema for contact form input DATA validation
class ContactSchema(BaseModel):
    name:str = Field(..., description="Name needed to save data")
    email:EmailStr = Field(..., description="Email required to respond the user")
    message:str= Field(...,description="Message is required")