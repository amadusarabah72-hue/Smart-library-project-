class BookModel:
    def __init__(self, db):
        self.db = db

    def create(self, title, author, genre):
        q = """
            INSERT INTO books (title, author, genre)
            VALUES (%s, %s, %s)
        """
        self.db.execute(q, (title, author, genre))

    def all(self):
        self.db.execute("SELECT * FROM books")
        return self.db.fetchall()
