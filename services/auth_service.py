from schemas.auth_schema import LoginSchema
from daos import auth_dao
from utils import generate_token

# ==============================
# FUNCTION TO PROCESS THE ADMIN CREDENTIAL --SERVICE LAYER
# ==============================
async def process_login_credential_service(credential:LoginSchema,db):
    credential_dict_data= credential.model_dump()
    email=credential_dict_data['email']
    is_user_exist= await auth_dao.find_login_credential_dao(email,db)
    if not is_user_exist:
        raise ValueError("Access denied! Admin access only. To reach out, please use the Contact form")
    
    password=credential_dict_data['password']
    if password == is_user_exist['password']:
        payload={
          "email":is_user_exist['email'],
          "role":"admin"
        }
        token = generate_token.generate_jwt_token(payload)
        return token
    else:
        return False

