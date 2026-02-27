import psycopg2
from config import DB_CONFIG


def get_connection():
    try:
        connection = psycopg2.connect(**DB_CONFIG)
        print("Подключение к БД успешно")
        return connection
    except Exception as e:
        print("Ошибка подключения:", e)
        return None