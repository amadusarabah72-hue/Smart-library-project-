from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton
from gui.books_gui import BooksGUI
from gui.members_gui import MembersGUI
from gui.book_clubs_gui import BookClubsGUI

class MainMenuGUI(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db

        self.setWindowTitle("Smart Library – Main Menu")

        layout = QVBoxLayout()

        btn_books = QPushButton("Manage Books")
        btn_members = QPushButton("Manage Members")
        btn_clubs = QPushButton("Manage Book Clubs")

        btn_books.clicked.connect(self.open_books)
        btn_members.clicked.connect(self.open_members)
        btn_clubs.clicked.connect(self.open_clubs)

        layout.addWidget(btn_books)
        layout.addWidget(btn_members)
        layout.addWidget(btn_clubs)

        self.setLayout(layout)

    def open_books(self):
        self.window = BooksGUI(self.db)
        self.window.show()

    def open_members(self):
        self.window = MembersGUI(self.db)
        self.window.show()

    def open_clubs(self):
        self.window = BookClubsGUI(self.db)
        self.window.show()
