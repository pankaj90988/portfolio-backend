# ==============================
# FUNCTION TO CHECK THE ADMIN CREDENTIAL IN DB --DAO LAYER
# ==============================
async def find_login_credential_dao(email,db):
    is_user_exist=await db.users.find_one({"email":email})
    return is_user_exist