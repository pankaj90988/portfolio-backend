from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from fastapi.exceptions import RequestValidationError
from routes.contact_routes import contactRouter
from routes.auth_routes import authRouter
from routes.add_new_project_routes import newProjectRouter
from routes.projects_routes import projectRouter
from config.db import connectDb,close_db_connection,get_db

# ==============================
# START-UP AND SHUTDOWN FUNCTION 
# ==============================
@asynccontextmanager
async def life_span(app:FastAPI):
    print("Starting server..")
    try:
        await connectDb()
        # db_name=get_db()
        # contact_collection=db_name['contact']
        # print("Databse name: ",db_name,"colllection name:",contact_collection)
    except Exception as e:
        print("Server not started something went wrong during startup:",e)
    
    yield

    try:
        await close_db_connection()
    except Exception as e:
        print("Something went wrong during shutting down:",e)


app=FastAPI(
    lifespan=life_span,
    title='Portfolio-Backend',
    docs_url=None,
    redoc_url=None,
    openapi_url=None
    )

origins = [
    "https://pankaj-portfolio-mwj4.onrender.com",
    "http://localhost:5173",
    "http://170.2.2.219:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(contactRouter,prefix="/api/contact-form",tags=['Contacts'])
app.include_router(projectRouter,prefix="/api/projects",tags=['Get All Projects'])
app.include_router(authRouter,prefix="/api/admin",tags=['Login'])
app.include_router(newProjectRouter,prefix="/api/admin",tags=['Add New Project'])



@app.get("/")
async def server_health():
    return{
        "message":"Server is running !"
    }
