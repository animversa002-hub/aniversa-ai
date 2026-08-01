"""
ui/settings.py
Part 1 - Base Settings Window for Zero Two AI
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton,
    QCheckBox, QFrame
)
from PySide6.QtCore import Qt


class SettingsWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Zero Two Settings")
        self.resize(500, 650)

        self.setStyleSheet("""
        QWidget{
            background:#111111;
            color:white;
            font-size:14px;
        }
        QLabel#title{
            color:#ff4fa3;
            font-size:24px;
            font-weight:bold;
        }
        QPushButton{
            background:#1d1d1d;
            border:1px solid #ff4fa3;
            border-radius:8px;
            padding:8px;
        }
        QPushButton:hover{
            background:#ff4fa3;
            color:black;
        }
        QCheckBox{
            spacing:8px;
        }
        """)

        layout = QVBoxLayout(self)

        title = QLabel("⚙ ZERO TWO SETTINGS")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        layout.addWidget(QLabel("👤 Account"))
        self.login_btn = QPushButton("Login")
        self.signup_btn = QPushButton("Sign Up")
        self.logout_btn = QPushButton("Logout")
        layout.addWidget(self.login_btn)
        layout.addWidget(self.signup_btn)
        layout.addWidget(self.logout_btn)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        layout.addWidget(line)

        layout.addWidget(QLabel("🧠 Memory"))
        self.memory = QCheckBox("Save Memory")
        self.memory.setChecked(True)
        layout.addWidget(self.memory)

        layout.addWidget(QLabel("🔍 Search History"))
        self.history = QCheckBox("Save Search History")
        self.history.setChecked(True)
        layout.addWidget(self.history)

        self.clear_history = QPushButton("Clear History")
        layout.addWidget(self.clear_history)

        layout.addStretch()

        self.close_btn = QPushButton("Close")
        self.close_btn.clicked.connect(self.close)
        layout.addWidget(self.close_btn)
