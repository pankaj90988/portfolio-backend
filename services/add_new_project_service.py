from utils import upload_image_to_cloudinary
from utils import destroy_image_from_cloudinary
from schemas.add_new_project_schema import NewProjectSchema
from models.add_new_project_model import NewProjectModel
from daos import add_new_project_dao
from bson import ObjectId

# ===============================
# SERVICE TO ADD NEW PROJECT
# ===============================
async def process_new_project_data(file,validated_data:NewProjectSchema,db):
    print("in service:",file.file)
    validated_data_dict=validated_data.model_dump()
    model_data=NewProjectModel(**validated_data_dict)
    model_data_dict=model_data.model_dump()

    file_bytes=await file.read()
    upload_result= await upload_image_to_cloudinary.image_upload_to_cloudinary(file_bytes)
    print("Cloudinary json: ",upload_result)

    if not upload_result:
        return upload_result
    
    secure_url=upload_result.get('secure_url')
    public_id=upload_result.get('public_id')
    model_data_dict['image_url'] = secure_url
    model_data_dict['public_id'] = public_id
    res = await add_new_project_dao.insert_new_project_record(model_data_dict,db)
    print("inserte servi: ",res)
    if not res:
        return res
    
    return str(res.inserted_id)
    

# ===============================
# SERVICE TO DELETE A PROJECT
# ===============================
async def remove_project_data(project_id,db):
    project_detail = await add_new_project_dao.find_project_by_project_id(project_id,db)
    if not project_detail:
        raise ValueError("Project not found in db!")
    public_id=project_detail.get('public_id')

    # DELETING THE IMAGE FROM CLOUDINARY BY PUBLIC ID
    if public_id:
        destroy_image_result=await destroy_image_from_cloudinary.delete_image_from_cloudinary(public_id)
        print("destroy result: ",destroy_image_result)
        if not destroy_image_result:
            raise ValueError("Unable to delete image from media storage!")
        
    # DELETING A PROJECT BY ID FROM DB
    delete_count=await add_new_project_dao.delete_project_record_by_id(project_id,db)

    if not delete_count:
        raise ValueError("Failed to delete project record from db!")
    return delete_count
        



    


        