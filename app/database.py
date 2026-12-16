import psycopg
from psycopg.rows import dict_row
from config import Config


def get_db_connection():
    return psycopg.connect(
        host=Config.DB_HOST,
        port=Config.DB_PORT,
        dbname=Config.DB_NAME,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        connect_timeout=5,
        row_factory=dict_row
    )
