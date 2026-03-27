from fastapi import APIRouter,Depends,HTTPException
from pymongo.errors import PyMongoError
from schemas.contact_schema import ContactSchema
from services import contact_service
from config.db import get_db
from services import contact_service

contactRouter=APIRouter()

# ==============================
# ROUTE TO ACCEPT THE MESSAGE
# ==============================
@contactRouter.post("/save-message")
async def save_contact_message(contact:ContactSchema,db=Depends(get_db)):
    try:
       
       inserted_id= await contact_service.process_contact_message(contact,db)
       if inserted_id:
           return{
               "message":"Thanks for reaching out! Your message has been saved.",
               "inserted_id":inserted_id
           }
       raise ValueError(inserted_id)
    except ValueError as e:
        print("value error save-message:",e)
        raise HTTPException(status_code=404,detail=str(e))
    except PyMongoError as db_error:
      print("error occured save-message error:",db_error)
      raise HTTPException(status_code=503,detail="Database connection failed. Please try again later!")
    except Exception as e:
        print(e)
        return {
            "message":str(e)
        }
    

# ==============================
# ROUTE TO GET ALL MESSAGE
# ==============================
@contactRouter.get("/get-allmessage")
async def get_all_message(db=Depends(get_db)):
    try: 
        
        data=await contact_service.fetch_all_message(db)
        if not data:
            raise ValueError("Message detail not found!")
        return{
            "message":"getting all message",
            "data":data
        }
    except ValueError as e:
        print("value error get-all-message:",e)
        raise HTTPException(status_code=404,detail=str(e))
    except PyMongoError as db_error:
      print("error occured Get-ALL Message error:",db_error)
      raise HTTPException(status_code=503,detail="Database connection failed. Please try again later!")
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))


# ==============================
# ROUTE TO DELETE A MESSAGE
# ==============================
@contactRouter.delete("/delete-message/{id}")
async def delete_message(id:str,db=Depends(get_db)):
    try:
        res=await contact_service.remove_message(id,db)
        if not res:
            raise ValueError("Unable to delete the message")
        return{
            "message":"Message deleted successfully",
            "status":"success"
        }
    except ValueError as e:
        print("ValueError:",e)
        raise HTTPException(status_code=404,detail=str(e))
    except PyMongoError as db_error:
      print("error occured db error:",db_error)
      raise HTTPException(status_code=503,detail="Database connection failed. Please try again later!")
    except Exception as e:
        print("Error Exception:",e)
        raise HTTPException(status_code=500,detail=str(e))
        