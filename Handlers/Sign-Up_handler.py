from Handlers import DB_connection_handler
from argon2 import PasswordHasher as ph

conn = DB_connection_handler.connect_db()
cursor = conn.cursor()