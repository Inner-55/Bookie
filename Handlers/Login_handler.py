from Handlers import DB_connection_handler
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, VerificationError
from dotenv import load_dotenv
from email.message import EmailMessage
import os
import secrets
import smtplib


# Initialize Argon2 correctly
ph = PasswordHasher()

# Load environment variables
current_file = os.path.realpath(__file__)
bookie_root = os.path.dirname(os.path.dirname(current_file))
env_path = os.path.join(bookie_root, ".env")
load_dotenv(dotenv_path=env_path)

smtp_host = os.getenv("SMTP_HOST")
smtp_port = int(os.getenv("SMTP_PORT", "587"))
smtp_user = os.getenv("SMTP_USERNAME")
smtp_password = os.getenv("SMTP_PASSWORD")


def OTP_GENERATOR():
    return str(secrets.randbelow(1_000_000)).zfill(6)


def LOGIN_EMAIL(email, otp):
    message = EmailMessage()
    message["Subject"] = "Bookie - Email Verification"
    message["From"] = "hello@demomailtrap.co"
    message["To"] = email

    message.set_content(
        f"Hello! Your Bookie verification code is: {otp}\n"
        "This code expires in 5 minutes."
    )

    with smtplib.SMTP(smtp_host, smtp_port, timeout=15) as server:
        server.starttls()
        server.login(smtp_user, smtp_password)
        server.send_message(message)


def LOGIN(email, password):
    """
    Checks the member's email and password.
    Sends an OTP if the credentials are correct.

    The OTP is returned internally to the API so it can
    verify the second login step. Do not send it to the frontend.
    """

    conn = DB_connection_handler.connect_db()

    try:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT member_id, password FROM members WHERE email = ?",
            (email,)
        )

        member = cursor.fetchone()

        if member is None:
            return {
                "success": False,
                "message": "Email not found. Please retype your email or create an account."
            }

        member_id, stored_password_hash = member

        try:
            ph.verify(stored_password_hash, password)

        except VerifyMismatchError:
            return {
                "success": False,
                "message": "Wrong password."
            }

        except VerificationError:
            return {
                "success": False,
                "message": "Password verification failed."
            }

        # Generate and send the OTP
        otp = OTP_GENERATOR()

        try:
            LOGIN_EMAIL(email, otp)
        except Exception:
            return {
                "success": False,
                "message": "We couldn't send your verification email. Please try again."
            }

        # Return the OTP only to the API, never directly to the browser.
        return {
            "success": True,
            "member_id": member_id,
            "email": email,
            "otp": otp
        }

    finally:
        conn.close()