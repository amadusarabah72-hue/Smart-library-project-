from PySide6.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QTableWidget, QTableWidgetItem
from models.book import BookModel

class BooksGUI(QWidget):
    def __init__(self, db):
        super().__init__()
        self.model = BookModel(db)

        self.setWindowTitle("Books Manager")

        layout = QVBoxLayout()

        self.title = QLineEdit()
        self.title.setPlaceholderText("Book Title")

        self.author = QLineEdit()
        self.author.setPlaceholderText("Author")

        self.genre = QLineEdit()
        self.genre.setPlaceholderText("Genre")

        btn = QPushButton("Add Book")
        btn.clicked.connect(self.add_book)

        self.table = QTableWidget()

        layout.addWidget(self.title)
        layout.addWidget(self.author)
        layout.addWidget(self.genre)
        layout.addWidget(btn)
        layout.addWidget(self.table)

        self.setLayout(layout)
        self.load()

    def load(self):
        data = self.model.all()
        self.table.setRowCount(len(data))
        self.table.setColumnCount(4)

        for row, item in enumerate(data):
            for col, value in enumerate(item):
                self.table.setItem(row, col, QTableWidgetItem(str(value)))

    def add_book(self):
        self.model.create(self.title.text(), self.author.text(), self.genre.text())
        self.load()
