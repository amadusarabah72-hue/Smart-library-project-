from PySide6.QtWidgets import QApplication
from database import Database
from gui.login_gui import LoginGUI
import sys

app = QApplication(sys.argv)

db = Database()
win = LoginGUI(db)
win.show()

sys.exit(app.exec())
