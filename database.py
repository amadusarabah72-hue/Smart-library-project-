import psycopg2

class Database:
    def __init__(self):
        self.conn = psycopg2.connect(
            dbname="smartlibrary",
            user="postgres",
            password="905004310",
            host="localhost",
            port=5433
        )
        self.cursor = self.conn.cursor()

    def execute(self, query, params=None):
        self.cursor.execute(query, params)
        self.conn.commit()

    def fetchall(self):
        return self.cursor.fetchall()

    def fetchone(self):
        return self.cursor.fetchone()
