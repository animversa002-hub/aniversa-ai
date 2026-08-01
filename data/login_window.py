import json
import os

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox
)


class LoginWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Zero Two Login")
        self.resize(400, 300)

        self.setStyleSheet("""
        QWidget{
            background:#111111;
            color:white;
        }

        QLabel{
            font-size:16px;
        }

        QLineEdit{
            background:#222222;
            color:white;
            border:1px solid #ff4fa3;
            border-radius:8px;
            padding:8px;
        }

        QPushButton{
            background:#ff4fa3;
            color:black;
            border-radius:8px;
            padding:10px;
            font-weight:bold;
        }

        QPushButton:hover{
            background:#ff77bb;
        }
        """)

        layout = QVBoxLayout(self)

        title = QLabel("👤 Login")
        layout.addWidget(title)

        self.username = QLineEdit()
        self.username.setPlaceholderText("Username")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.Password)

        self.login_btn = QPushButton("Login")

        layout.addWidget(self.username)
        layout.addWidget(self.password)
        layout.addWidget(self.login_btn)

        self.login_btn.clicked.connect(self.login)

    def login(self):

        if not os.path.exists("data/account.json"):
            QMessageBox.warning(
                self,
                "Error",
                "No account found. Please Sign Up first."
            )
            return

        with open("data/account.json", "r", encoding="utf-8") as f:
            account = json.load(f)

        if (
            self.username.text() == account["username"]
            and
            self.password.text() == account["password"]
        ):

            account["logged_in"] = True

            with open(
                "data/account.json",
                "w",
                encoding="utf-8"
            ) as f:
                json.dump(account, f, indent=4)

            QMessageBox.information(
                self,
                "Success",
                "Login Successful!"
            )

            self.close()

        else:

            QMessageBox.warning(
                self,
                "Error",
                "Invalid Username or Password"
            )