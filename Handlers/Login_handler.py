from Handlers import DB_connection_handler


conn = DB_connection_handler.connect_db()
cursor = conn.cursor()