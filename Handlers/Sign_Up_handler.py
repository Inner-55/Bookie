from Handlers import DB_connection_handler
from argon2 import PasswordHasher as ph
from dotenv import load_dotenv
import os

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

    return "Input validation successful."

#testing
def test_env():

    test_score = 0
    try:
        assert smtp_host is not None or smtp_host is not None
        print("Pass")
        test_score += 1
    except AssertionError:
        test_score -= 1
        print("SMTP_HOST and/or SMTP_PORT are required.")
        exit(1)

    try:
        assert smtp_port is not None or smtp_port is not None
        print("Pass")
        test_score += 1
    except AssertionError:
        test_score -= 1
        print("SMTP_PORT are required.")
        exit(1)

    try:
        assert smtp_user is not None or smtp_user is not None
        print("Pass")
        test_score += 1
    except AssertionError:
        test_score -= 1
        print("SMTP_USERNAME and SMTP_PASSWORD are required.")
        exit(1)

    try:
        assert smtp_password is not None or smtp_password is not None
        print("Pass")
        test_score += 1
    except AssertionError:
        test_score -= 1
        print("SMTP_PASSWORD are required.")
        exit(1)

    if test_score == 4:
        return f"Testing completed {test_score}/4 passed"
    else :
        return f"Testing completed {test_score}/4 failed"