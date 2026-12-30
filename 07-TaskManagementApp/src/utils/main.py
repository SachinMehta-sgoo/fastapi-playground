from fastapi import FastAPI
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from typing import List

# SMTP connection settings for sending emails (use .env via settings in production)
conf = ConnectionConfig(
    MAIL_USERNAME = "fastapi@gmail.com",
    MAIL_PASSWORD = "app_password",
    MAIL_FROM = "fastapi@email.com",
    MAIL_PORT = 587,
    MAIL_SERVER = "smtp.gmail.com",
    MAIL_FROM_NAME="FastAPI Learning",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)

# Sends an HTML registration confirmation email to the provided recipient list
async def send_email(emails: List[str]):
    html = """<p>Hi thanks for registration</p> """

    message = MessageSchema(
        subject="Registration Confirm",
        recipients=emails,
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    return {"message": "email sent successfully"}