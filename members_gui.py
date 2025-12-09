from PySide6.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem
from models.member import MemberModel

class MembersGUI(QWidget):
    def __init__(self, db):
        super().__init__()
        self.model = MemberModel(db)

        layout = QVBoxLayout()

        self.name = QLineEdit()
        self.name.setPlaceholderText("Member Name")

        self.email = QLineEdit()
        self.email.setPlaceholderText("Email")

        btn = QPushButton("Add Member")
        btn.clicked.connect(self.add_member)

        self.table = QTableWidget()

        layout.addWidget(self.name)
        layout.addWidget(self.email)
        layout.addWidget(btn)
        layout.addWidget(self.table)

        self.setLayout(layout)
        self.load()

    def load(self):
        data = self.model.all()
        self.table.setRowCount(len(data))
        self.table.setColumnCount(3)

        for r, item in enumerate(data):
            for c, value in enumerate(item):
                self.table.setItem(r, c, QTableWidgetItem(str(value)))

    def add_member(self):
        self.model.create(self.name.text(), self.email.text())
        self.load()
