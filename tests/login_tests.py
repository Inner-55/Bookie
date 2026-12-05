from Handlers import DB_connection_handler
from argon2 import PasswordHasher as ph, PasswordHasher
from argon2.exceptions import VerifyMismatchError, VerificationError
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

ph = PasswordHasher()

smtp_host = os.getenv("SMTP_HOST")
smtp_port = int(os.getenv("SMTP_PORT"))
smtp_user = os.getenv("SMTP_USERNAME")
smtp_password = os.getenv("SMTP_PASSWORD")


def OTP_GENERATOR():
    otp = str(secrets.randbelow(1000000)).zfill(6)
    return otp


def LOGIN_EMAIL(email, otp):
    message = EmailMessage()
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



def LOGIN(email, password):

    cursor.execute(
        "SELECT password FROM members WHERE email = ?",
        (email,)
    )

    registered_password = cursor.fetchone()

    # Check if email exists
    if registered_password is None:
        return "Email not found. Please retype your email or create a new account."

    # Get stored password hash
    registered_password = registered_password[0]

    # Step 3: Verify the password
    try:
        ph.verify(registered_password, password)

    except VerifyMismatchError:
        return "Wrong password."

    except VerificationError:
        return "Password verification failed."

    # Generate and send OTP
    otp = OTP_GENERATOR()
    LOGIN_EMAIL(email, otp)

    # Check OTP
    user_otp = input("Please enter the OTP: ")

    if user_otp != otp:
        return "Wrong OTP."

    return "OTP verified. Welcome back!"