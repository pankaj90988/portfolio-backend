from schemas.contact_schema import ContactSchema
from models.contact_model import ContactModel
from utils.send_email import send_email_to_admin
from daos import contact_dao
from bson import ObjectId

# ==============================
# SERVICE-> FUNCTION TO PROCESS MESSAGE FROM CONTACT FORM AND SEND IT TO DAO
# ==============================
async def process_contact_message(contact:ContactSchema,db):
    # converting pydantic object into python dictionary
    contact_dict=contact.model_dump()

    # PREPARING DATA FOR SENDING AN EMAIL TO USER AND ADMIN -> Sendgrid free trial has been finished for my account
    # name=contact_dict['name']
    # email=contact_dict['email']
    # message=contact_dict['message']
    # issent=send_email_to_admin(name,email,message)
    # print("Is: ",issent)
    # if issent:
    #     return{
    #        "message":"Thanks for reaching out! Your message has been sent directly to my inbox. I'll get back to you soon"
    #      }
    # else:
    #     return{
    #         "message":"Something went wrong. Please try again later."
    #     }
    

    # unpackinng the python diction with with ** opertor in contact model
    contact_model_data=ContactModel(**contact_dict)
    
    # convert pydantic model object into python dictionary
    final_contact_dict=contact_model_data.model_dump()
    new_id = await contact_dao.insert_contact_message(final_contact_dict,db)
    print("Unpacking: ",final_contact_dict)
    if new_id:
        return str(new_id.inserted_id)
    
    return new_id


# ==============================
# SERVICE LAYER-> FUNCTION TO PROCESS THE MESSAGE RECIEVED FROM DAO
# ==============================
async def fetch_all_message(db):
    messages=await contact_dao.find_message_record(db)

    all_message=[]
    # converting Mongodb Object id into string because object Id is not readable by frontend
    for message in messages:
        message['_id']=str(message['_id'])
        all_message.append(message)
    return all_message


# ==============================
# SERVICE-> FUNCTION TO REMOVE A MESSAGE BY ID
# ==============================
async def remove_message(id,db):
    _id=ObjectId(id)
    res= await contact_dao.delete_message_record(_id,db)
    print("at serrvice:",res)
    return res