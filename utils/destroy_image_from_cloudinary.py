import asyncio
import cloudinary.uploader

# ==============================
# ASYNC FUNCTION TO DESTROY IMAGE FROM CLOUDINARY BY USING public_id which is given by cloudinary
# ==============================
async def delete_image_from_cloudinary(public_id):
    try:
        result=await asyncio.to_thread(cloudinary.uploader.destroy,public_id)
        return result
    except Exception as e:
        print("Error occured during Image deletion from coundinary:",e)
        return None