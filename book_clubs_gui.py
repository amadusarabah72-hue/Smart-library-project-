from PySide6.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem
from models.book_club import BookClubModel

class BookClubsGUI(QWidget):
    def __init__(self, db):
        super().__init__()
        self.model = BookClubModel(db)

        layout = QVBoxLayout()

        self.name = QLineEdit()
        self.name.setPlaceholderText("Club Name")

        self.desc = QLineEdit()
        self.desc.setPlaceholderText("Description")

        btn = QPushButton("Create Book Club")
        btn.clicked.connect(self.add_club)

        self.table = QTableWidget()

        layout.addWidget(self.name)
        layout.addWidget(self.desc)
        layout.addWidget(btn)
        layout.addWidget(self.table)

        self.setLayout(layout)
        self.load()

    def load(self):
        data = self.model.all()
        self.table.setRowCount(len(data))
        self.table.setColumnCount(3)

        for r, item in enumerate(data):
            for c, v in enumerate(item):
                self.table.setItem(r, c, QTableWidgetItem(str(v)))

    def add_club(self):
        self.model.create(self.name.text(), self.desc.text())
        self.load()
