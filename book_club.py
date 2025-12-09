class BookClubModel:
    def __init__(self, db):
        self.db = db

    def create(self, club_name, description):
        q = """
            INSERT INTO book_clubs (club_name, description)
            VALUES (%s, %s)
        """
        self.db.execute(q, (club_name, description))

    def all(self):
        self.db.execute("SELECT * FROM book_clubs")
        return self.db.fetchall()
