from pymongo import AsyncMongoClient
from dotenv import load_dotenv
import os
load_dotenv()

MONGODB_URI=os.getenv('MONGODB_URI'," ")
DB_NAME=os.getenv('DB_NAME'," ")


class Database():
    client: AsyncMongoClient | None =None

# ==============================
# CREATING INSTANCE OF DATABSE CLASS
# ==============================
db_instance=Database()


# ==============================
# CONNECTING WITH MONGODB ATLAS CLOUD DATABASE
# ==============================
async def connectDb():
    print("Connecting to database..")
    db_instance.client=AsyncMongoClient(MONGODB_URI)
    try:
        await db_instance.client.admin.command('ping')
        print("Database connected successfully with server")
    except Exception as e:
        print("Conection failed to database:",e)
        raise(e)


# ==============================
# FUNCTION TO GET THE DATABASE
# ==============================
def get_db():
    if db_instance.client is None:
        print("Not connected to db")
        raise Exception("Not connected to database")
    else:
        return db_instance.client[DB_NAME]
    

# ==============================
# FUNCTION TO CLOSE DB CONNECTION
# ==============================
async def close_db_connection():
    print("Shutting down server..")
    if db_instance.client:
        await db_instance.client.close()
        print("Server shutdown successfully")
        db_instance.client=None
    else:
        print("Client is found with None")