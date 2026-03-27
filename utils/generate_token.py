import jwt
from dotenv import load_dotenv
import os
load_dotenv()

JWT_SECRET_KEY=os.getenv('JWT_SECRET_KEY',"")

# ==============================
# FUNCTION TO GENERATE JWT TOKEN
# ==============================
def generate_jwt_token(payload):
    encoded_token = jwt.encode(payload, JWT_SECRET_KEY, algorithm="HS256")
    return encoded_token


payload={
    "email":'admin'
}
if __name__ == "__main__":
    generate_jwt_token(payload)


