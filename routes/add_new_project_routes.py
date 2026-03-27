from fastapi import APIRouter,File,UploadFile,Form,HTTPException,Depends
from pymongo.errors import PyMongoError
from config.db import get_db
from pydantic import ValidationError
from services import add_new_project_service
from schemas.add_new_project_schema import NewProjectSchema
import json

# ===============================
# CREATING GROUP ROUTER INSTANCE FOR ADD NEW PROJECT
# ===============================
newProjectRouter=APIRouter()

# ===============================
# ROUTER TO FOR ADD NEW PROJECT
# ===============================
@newProjectRouter.post("/add-new-project")
async def add_new_project(file:UploadFile=File(...),project_textdata:str=Form(...),db=Depends(get_db)):
  try:
    #  PARSING THE STRING DATA FROM FORMDATA INTO DICTIONARY
     parse_dict=json.loads(project_textdata)

    #  VALIDATING INPUT TEXT DATA BY PYDANTIC MODEL NEWPROJECTSCHEMA
     validated_data = NewProjectSchema(**parse_dict)
    
     res=await add_new_project_service.process_new_project_data(file,validated_data,db)
          
     if not res:
       raise HTTPException(status_code=500,detail="Image upload failed. Project was not saved")
          
     return{
       "message":"Project added to your project section",
       "inserted_id":res
     } 
  except ValidationError as e:
      print("validation error:",e.errors())
      raise HTTPException(status_code=422,detail=e.errors())
  except PyMongoError as db_error:
     print("error occured db error:",db_error)
     raise HTTPException(status_code=503,detail="Database connection failed. Please try again later!")
  except Exception as e:
      print("except hello: ",e)
      raise HTTPException(status_code=500,detail=str(e))
  
  
# ===============================
# ROUTE TO DELETE A PROJECT
# ===============================
@newProjectRouter.delete("/delete-project/{project_id}")
async def delete_project_by_id(project_id:str,db=Depends(get_db)):
   try:
      service_res=await add_new_project_service.remove_project_data(project_id,db)
      return{
         "message":"Project has been removed",
         "deleted_count":service_res
      }
   except ValueError as e:
     print("value error: ",e)
     raise HTTPException(status_code=404,detail=str(e))
   except PyMongoError as db_error:
     print("error occured db error:",db_error)
     raise HTTPException(status_code=503,detail="Database connection failed. Please try again later!")
   except Exception as e:
    print("except hello: ",e)
    raise HTTPException(status_code=500,detail=str(e))
    
