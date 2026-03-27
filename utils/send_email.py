import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from dotenv import load_dotenv
load_dotenv()

PORTFOLIO_SENDGRID_API_KEY=os.getenv('PORTFOLIO_SENDGRID_API_KEY')
SENDER_EMAIL=os.getenv('SENDER_EMAIL')
RECIEVER_EMAIL=os.getenv('RECIEVER_EMAIL')

# ==============================
# FUNCTION TO SEND EMAIL  //currently free trial of sendgrid for my account has been 
# finished later on try to implement another service to send email
# ==============================
def send_email_to_admin(name,email,message):

    # CREATING A MAIL BOX BY USING MAIL OBJECT OF SENDGRID
    message = Mail(
        from_email=SENDER_EMAIL,
        to_emails=RECIEVER_EMAIL,
        subject=f"New Portfolio Message from {name}",
        html_content= f"""
        <div style="font-family: Arial, sans-serif; max-width: 600px; margin: auto; padding: 20px; border: 1px solid #eaeaea; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.05);">
                <h2 style="color: #333; border-bottom: 2px solid #007BFF; padding-bottom: 10px;">
                    New Contact Form Submission
                </h2>
                <p style="font-size: 16px; color: #555;">
                    You have received a new message from your portfolio website:
                </p>
    
                <div style="background-color: #f8f9fa; padding: 15px; border-radius: 8px; margin-top: 20px;">
                      <p style="margin: 0 0 10px 0; font-size: 15px;">
                             <strong style="color: #333;">Name:</strong> {name}
                      </p>
                      <p style="margin: 0 0 15px 0; font-size: 15px;">
                             <strong style="color: #333;">Email:</strong> 
                             <a href="mailto:{email}" style="color: #007BFF; text-decoration: none;">{email}</a>
                       </p>
                       <p style="margin: 0 0 5px 0; font-size: 15px;">
                             <strong style="color: #333;">Message:</strong>
                       </p>
                      <div style="background-color: #ffffff; padding: 15px; border-left: 4px solid #007BFF; border-radius: 4px; color: #444; font-style: italic; white-space: pre-wrap;">
                         {message}
                      </div>
                </div>
                <p style="font-size: 12px; color: #999; margin-top: 30px; text-align: center;">
                   This is an automated notification from your Full Stack Portfolio.
                </p>
        </div>"""
        )
    try:
       send_grid_client = SendGridAPIClient(PORTFOLIO_SENDGRID_API_KEY)
       send_grid_client.send(message)
       return True
    except Exception as e:
       print(e)
       return False

