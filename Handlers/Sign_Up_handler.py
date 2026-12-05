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

def Sign_Up(firstname, lastname, email, password):

    #runs a query that checks if email exisit in db
    cursor.execute(
        "SELECT * FROM members WHERE email = ?",
        (email,)
    )

    exisited_email = cursor.fetchone()

    # if the query return matching data it won't let user sign in it will as to login
    if exisited_email is not None:
        test_message = "Account already exists! Please log in."
    else:
        #if not exisit it will load everything

        ph = PasswordHasher()
        message = EmailMessage()

        #generate otp code
        otp = str(secrets.randbelow(1000000)).zfill(6)

        #send otp code to user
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
            #validate otp code
            check_otp = input("Please enter your OTP: ")
            if check_otp == otp:
                test_message = "OTP checked you're clear"

                hashed_password = ph.hash(password)

                #if user otp is same as generated otp code then insert user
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
                # if not return "OTP was not correct" and close
                test_message = "OTP was not correct"


    return test_message