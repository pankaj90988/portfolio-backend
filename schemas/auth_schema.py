from pydantic import BaseModel,Field,EmailStr

# SCHEMA TO VALIDATE LOGIN CREDENTIAL
class LoginSchema(BaseModel):
    email:EmailStr=Field(...,description="Email is required for login")
    password:str=Field(...,description="Password is required for login")