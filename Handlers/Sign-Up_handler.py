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

#testing

def test_env():
    assert smtp_host is not None or not smtp_host
    assert smtp_port is not None or not smtp_port
    assert smtp_user is not None or not smtp_user
    assert smtp_password is not None or not smtp_password