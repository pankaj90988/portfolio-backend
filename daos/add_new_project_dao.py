from bson import ObjectId

# ===============================
# FUNCTION TO INSERT A NEW PROJECT IN DB
# ===============================
async def insert_new_project_record(model_data_dict,db):
    insert_res=await db.projects.insert_one(model_data_dict)
    return insert_res


# ===============================
# FUNCTION TO FIND A PROJECT BY ID(Object Id) TO DELETE IT FROM CLOUDINARY AND DB
# ===============================
async def find_project_by_project_id(project_id,db):
    project_detail=await db.projects.find_one({"_id":ObjectId(project_id)})
    return project_detail


# ===============================
# FUNCTION TO DELETE A PROJECT BY ITS ID FROM DB
# ===============================
async def delete_project_record_by_id(project_id,db):
    result=await db.projects.delete_one({"_id":ObjectId(project_id)})
    print("dele:",result.deleted_count)
    return result.deleted_count