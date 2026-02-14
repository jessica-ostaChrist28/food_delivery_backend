import cx_Oracle

def get_connection():
    return cx_Oracle.connect(
        user="system",
        password="system",
        dsn="localhost:1521/XE"
    )
