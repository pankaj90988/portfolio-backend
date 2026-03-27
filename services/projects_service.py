from daos import projects_dao

# ==============================
# SERVICE-> FUNCTION TO FETCH ALL PROJECTS DETAILS
# ==============================
async def fetch_all_projects(db):
    res=await projects_dao.find_all_projects_record(db)
    if res:
        all_projects=[]
        for project in res:
            project["_id"]=str(project['_id'])
            all_projects.append(project);
        
        return all_projects
    
    return res
