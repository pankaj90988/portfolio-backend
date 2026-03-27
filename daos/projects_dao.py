# ==============================
# DAO-> FUNCTION TO FIND ALL PROJECTS DETAILS FROM DB
# ==============================
async def find_all_projects_record(db):
    res=await db.projects.find({}).to_list(length=None)
    return res
