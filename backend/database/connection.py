import psycopg2


def get_connection():
    connection = psycopg2.connect(
        host="localhost",
        port=5432,
        database="contextos",
        user="postgres",
        password="Shinchan@2007"
    )

    return connection