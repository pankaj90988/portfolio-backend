from dotenv import load_dotenv
import asyncio
import os
import cloudinary
import cloudinary.uploader
load_dotenv()


cloudinary.config( 
  cloud_name = os.getenv('CLOUD_NAME',''), 
  api_key = os.getenv('CLOUD_API_KEY',''), 
  api_secret = os.getenv('CLOUD_API_SECRET',''),
  secure=True 
)

# ==============================
# ASYNC FUNCTION TO UPLOAD IMAGE ON CLOUDINARY
# ==============================
async def image_upload_to_cloudinary(file_bytes:bytes):
    try:
        # print("in upload utitly:",file_bytes)
        upload_result=await asyncio.to_thread(cloudinary.uploader.upload,file_bytes,folder="portfolio_project")
        return upload_result
    except Exception as e:
        print("Error ocurred during image upload:",e)
        return None
    
