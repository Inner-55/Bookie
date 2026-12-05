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

#Test Passed
# it tests the connection between the app and the smtp server
def test_smtp_connection_test():
    test_message = None
    try:
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_password)
            test_message = "Successfully connected to Mailtrap!"
            return test_message
    except Exception as e:
        test_message = f"Connection failed: {e}"
        return test_message

#Test Passed
# it tests the messaging system
def test_smtp_email_message_test():
    test_message = None
    message = EmailMessage()

    try:
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_password)

            message["Subject"] = "Bookie - SMTP Test"
            message["From"] = "hello@demomailtrap.co"
            message["To"] = "mohammedalshahrani927@gmail.com"

            message.set_content(
                "Hello! This is our first test email from Bookie."
            )

            server.send_message(message)

            test_message = "Email successfully sent to Mailtrap!"

    except Exception as e:
        test_message = f"Email sending failed: {e}"

    return test_message

#Test Passed
# it tests otp generation
def test_generate_otp():
    otp = str(secrets.randbelow(1000000)).zfill(6)
    return otp

#Test Passed
# it tests sign up / creating new users
def test_sign_up(firstname, lastname, email, password):
    cursor.execute(
        "SELECT * FROM members WHERE email = ?",
        (email,)
    )

    exisited_email = cursor.fetchone()
    if exisited_email is not None:
        test_message = "Email already registered!"
    else:
        ph = PasswordHasher()
        message = EmailMessage()
        otp = str(secrets.randbelow(1000000)).zfill(6)
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_password)

            message["Subject"] = "Bookie - SMTP Test"
            message["From"] = "hello@demomailtrap.co"
            message["To"] = "mohammedalshahrani927@gmail.com"

            message.set_content(
                f"Hello! Your Bookie verification code is: {otp}"
            )

            server.send_message(message)

            check_otp = input("Please enter your OTP: ")
            if check_otp == otp:
                test_message = "OTP checked you're clear"

                hashed_password = ph.hash(password)

                cursor.execute(
                    """
                    INSERT INTO members (firstname, lastname, email, password, join_date)
                    VALUES (?, ?, ?, ?, DATE ('now'))
                    """,
                    (firstname, lastname, email, hashed_password)
                )

                conn.commit()
                conn.close()
            else:
                test_message = "OTP was not correct"


    return test_message