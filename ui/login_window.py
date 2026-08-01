"""
ui/login_window.py
"""

from PySide6.QtWidgets import QWidget,QVBoxLayout,QLabel,QLineEdit,QPushButton,QMessageBox

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Zero Two Login")
        self.resize(380,260)
        self.setStyleSheet("""
        QWidget{background:#111;color:white;}
        QPushButton{background:#ff4fa3;color:black;padding:8px;border-radius:8px;}
        QLineEdit{padding:6px;border:1px solid #ff4fa3;background:#222;color:white;}
        """)
        layout=QVBoxLayout(self)
        layout.addWidget(QLabel("👤 Login"))
        self.user=QLineEdit()
        self.user.setPlaceholderText("Username")
        self.password=QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.Password)
        self.login_btn=QPushButton("Login")
        self.login_btn.clicked.connect(self.login)
        layout.addWidget(self.user)
        layout.addWidget(self.password)
        layout.addWidget(self.login_btn)

    def login(self):
        if self.user.text().strip() and self.password.text().strip():
            QMessageBox.information(self,"Success","Login successful (demo).")
            self.close()
        else:
            QMessageBox.warning(self,"Error","Enter username and password.")
