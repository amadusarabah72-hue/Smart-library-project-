class UserModel:
    def __init__(self, db):
        self.db = db

    def create(self, username, password):
        query = """
            INSERT INTO users (username, password)
            VALUES (%s, %s) RETURNING user_id
        """
        self.db.execute(query, (username, password))
        return self.db.fetchone()[0]

    def login(self, username, password):
        q = "SELECT * FROM users WHERE username=%s AND password=%s"
        self.db.execute(q, (username, password))
        return self.db.fetchone()

    def all(self):
        self.db.execute("SELECT * FROM users")
        return self.db.fetchall()
