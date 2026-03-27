from fastapi import APIRouter,Depends,HTTPException
from pymongo.errors import PyMongoError
from config.db import get_db
from services import projects_service

projectRouter=APIRouter()

# ==============================
# ROUTE-> TO GET ALL PROJECTS DETAILS
# ==============================
@projectRouter.get("/get-all-projects")
async def get_all_projects(db=Depends(get_db)):
    try:
        res=await projects_service.fetch_all_projects(db)

        if not res:
            raise ValueError("Projects not found !")
        
        return{
            "message":"Getting all projects successfully",
            "data":res
        }
        
    except ValueError as e:
        print("ValueError in get-all-project:",e)
        raise HTTPException(status_code=404,detail=str(e))
    except PyMongoError as db_error:
      print("error occured in get-all-project db error:",db_error)
      raise HTTPException(status_code=503,detail="Database connection failed. Please try again later!")
    except Exception as e:
        print("Exception error in get-all-project:",e)
        raise HTTPException(status_code=404,detail=str(e))
