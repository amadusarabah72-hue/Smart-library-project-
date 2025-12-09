from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from gui.main_menu_gui import MainMenuGUI   # FIXED IMPORT

class LoginGUI(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        from models.user import UserModel
        self.user_model = UserModel(db)

        self.setWindowTitle("Smart Library Login")

        layout = QVBoxLayout()

        self.username = QLineEdit()
        self.username.setPlaceholderText("Username")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.Password)

        btn = QPushButton("Login")
        btn.clicked.connect(self.do_login)

        layout.addWidget(QLabel("Login to Smart Library"))
        layout.addWidget(self.username)
        layout.addWidget(self.password)
        layout.addWidget(btn)

        self.setLayout(layout)

    def do_login(self):
        user = self.user_model.login(
            self.username.text(),
            self.password.text()
        )

        if user:
            self.menu = MainMenuGUI(self.db)
            self.menu.show()
            self.close()
        else:
            QMessageBox.warning(self, "Error", "Invalid login")
