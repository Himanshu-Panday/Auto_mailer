import smtplib
from email.message import EmailMessage
import os

# ================= CONFIG =================
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "pshimanshu595@gmail.com" #put your email here
APP_PASSWORD = "PASSWORD" #put your app password here

SUBJECT = "Job Application – Resume Attached"
BODY = """
Hello,

Please find my resume attached for your review.

Thank you for your time and consideration.

Regards,
Himanshu Panday
"""

ATTACHMENT_PATH = "Resume.pdf"
# ==========================================

def send_email(receiver_email):
    msg = EmailMessage()
    msg["From"] = 'Himanshu Panday'
    msg["To"] = receiver_email
    msg["Subject"] = SUBJECT
    msg.set_content(BODY)

    # Attach PDF
    if os.path.exists(ATTACHMENT_PATH):
        with open(ATTACHMENT_PATH, "rb") as f:
            file_data = f.read()
            file_name = os.path.basename(ATTACHMENT_PATH)

        msg.add_attachment(
            file_data,
            maintype="application",
            subtype="pdf",
            filename=file_name
        )
    else:
        print("❌ resume.pdf not found")
        return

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
