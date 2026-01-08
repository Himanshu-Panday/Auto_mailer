import smtplib
from email.message import EmailMessage

# ================= CONFIG =================
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "email@gmail.com" #put your email address
APP_PASSWORD = "App Password" #generate your app password and then put it here

SUBJECT = "Application for Python developer"
BODY = """
Hello,

I'm applying to your organization

Regards,
Himanshu Panday
"""
# ==========================================

def send_email(receiver_email):
    msg = EmailMessage()
    msg["From"] = 'Himanshu Panday' #Put your name here
    msg["To"] = receiver_email
    msg["Subject"] = SUBJECT
    msg.set_content(BODY)

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, APP_PASSWORD)
            server.send_message(msg)
            print(f"✅ Email sent to {receiver_email}")
    except Exception as e:
        print(f"❌ Failed to send to {receiver_email}: {e}")

def read_emails_and_send(file_path):
    with open(file_path, "r") as file:
        emails = file.readlines()

    for email in emails:
        email = email.strip()
        if email:
            send_email(email)

if __name__ == "__main__":
    read_emails_and_send("emails.txt")
