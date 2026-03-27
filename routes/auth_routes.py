from fastapi import APIRouter,Depends,HTTPException
from pymongo.errors import PyMongoError
from config.db import get_db
from services import auth_service
from schemas.auth_schema import LoginSchema

authRouter=APIRouter()

# ==============================
# ROUTE FOR ADMIN-LOGIN FORM
# ==============================
@authRouter.post("/auth/admin-login")
async def logged_in_admin(credential:LoginSchema,db=Depends(get_db)):
    try:
        res= await auth_service.process_login_credential_service(credential,db)
        print("Get from services: ",res)
        if not res:
           raise ValueError("Invalid admin credential")
        return {
           "message":"Logged in successfully",
           "status":"success",
           "jwt_token":res
        }
    except ValueError as e:
      print("value error: ",e)
      raise HTTPException(status_code=403,detail=str(e))
    except PyMongoError as db_error:
      print("error occured db error:",db_error)
      raise HTTPException(status_code=503,detail="Database connection failed. Please try again later!")
    except Exception as e:
        print("Geeting from uppper fun: ",e)
        raise HTTPException(status_code=400,detail=str(e))

    