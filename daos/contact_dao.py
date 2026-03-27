# ==============================
# DAO(DATA ACCESS OBJECT)-> FUNCTION TO INSERT MESSAGE FROM CONTACT FORM
# ==============================
async def insert_contact_message(final_contact_dict,db):
    inserted_item_id=await db.contacts.insert_one(final_contact_dict)
    print("Inside dao inserted item: ",inserted_item_id)
    return inserted_item_id


# ==============================
# DAO-> FUNCTION TO FIND ALL MESSAGES FROM DB
# ==============================
async def find_message_record(db):
    messages=await db.contacts.find({}).to_list(length=None)
    return messages


# ==============================
# DAO-> FUNCTION TO DELETE A MESSAGE FROM DB
# ==============================
async def delete_message_record(_id,db):
    res=await db.contacts.delete_one({"_id":_id})
    print("Res: ",res)
    return res