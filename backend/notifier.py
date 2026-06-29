import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from dotenv import load_dotenv

load_dotenv()

SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
DOCTOR_EMAIL = os.getenv("DOCTOR_EMAIL")

def send_alert_email(subject: str, content: str):
    if not SENDGRID_API_KEY or not SENDER_EMAIL or not DOCTOR_EMAIL:
        print("SendGrid credentials not fully configured. Skipping email.")
        return False

    message = Mail(
        from_email=SENDER_EMAIL,
        to_emails=DOCTOR_EMAIL,
        subject=subject,
        html_content=f"<strong>Alert from MediEdge Agent:</strong><br><p>{content}</p>")
    
    try:
        sg = SendGridAPIClient(SENDGRID_API_KEY)
        response = sg.send(message)
        print(f"Email sent, status code: {response.status_code}")
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False
