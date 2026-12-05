from http import server

from Handlers import DB_connection_handler
from argon2 import PasswordHasher as ph, PasswordHasher
from dotenv import load_dotenv
import smtplib
from email.message import EmailMessage
import os
import secrets

current_file = os.path.realpath(__file__)
bookie_root = os.path.dirname(os.path.dirname(current_file))
env_path = os.path.join(bookie_root, ".env")
load_dotenv(dotenv_path=env_path)
conn = DB_connection_handler.connect_db()
cursor = conn.cursor()

smtp_host = os.getenv("SMTP_HOST")
smtp_port = int(os.getenv("SMTP_PORT"))
smtp_user = os.getenv("SMTP_USERNAME")
smtp_password = os.getenv("SMTP_PASSWORD")

def OTP_GENERATOR():
    otp = str(secrets.randbelow(1000000)).zfill(6)
    return otp


def EMAIL_GENERATOR(email, otp):
    message = EmailMessage()

    try:
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_password)

            message["Subject"] = "Bookie - Email Verification"
            message["From"] = "hello@demomailtrap.co"
            message["To"] = email

            message.set_content(
                f"Hello! Your Bookie verification code is: {otp}"
            )

            server.send_message(message)

        return True

    except Exception as e:
        print(f"Email sending failed: {e}")
        return False


def SIGN_UP(firstname, lastname, email, password):

    cursor.execute(
        "SELECT * FROM members WHERE email = ?",
        (email,)
    )

    exisited_email = cursor.fetchone()

    if exisited_email is not None:
        return "Account already exists! Please log in."

    otp = OTP_GENERATOR()

    email_sent = EMAIL_GENERATOR(email, otp)

    if not email_sent:
        return "Could not send verification email."

    user_otp = input("Enter your OTP: ")

    if user_otp != otp:
        return "Invalid OTP!"

    ph = PasswordHasher()
    hashed_password = ph.hash(password)

    cursor.execute(
        """
        INSERT INTO members
        (firstname, lastname, email, password, join_date)
        VALUES (?, ?, ?, ?, DATE('now'))
        """,
        (firstname, lastname, email, hashed_password)
    )

    conn.commit()
    conn.close()

    return "User Inserted Successfully!"