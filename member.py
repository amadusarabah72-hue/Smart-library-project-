class MemberModel:
    def __init__(self, db):
        self.db = db

    def create(self, name, email):
        q = "INSERT INTO members (name, email) VALUES (%s, %s)"
        self.db.execute(q, (name, email))

    def all(self):
        self.db.execute("SELECT * FROM members")
        return self.db.fetchall()
