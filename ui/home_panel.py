from pathlib import Path

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton
)

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap


class HomePanel(QWidget):

    start_clicked = Signal()

    def __init__(self):
        super().__init__()

        self.setObjectName("homePanel")

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(20)

        # ==========================
        # Logo
        # ==========================

        self.logo = QLabel()
        self.logo.setAlignment(Qt.AlignCenter)

        logo_path = (
            Path(__file__).resolve().parent.parent
            / "assets"
            / "logo.png"
        )

        pixmap = QPixmap(str(logo_path))

        if not pixmap.isNull():
            self.logo.setPixmap(
                pixmap.scaled(
                    220,
                    220,
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation
                )
            )
        else:
            self.logo.setText("Logo Not Found")

        layout.addWidget(self.logo)

        # ==========================
        # Title
        # ==========================

        title = QLabel("ZERO TWO AI")
        title.setObjectName("homeTitle")
        title.setAlignment(Qt.AlignCenter)

        layout.addWidget(title)

        # ==========================
        # Welcome Text
        # ==========================

        welcome = QLabel(
            "Welcome Hiro ❤️\n\n"
            "Your Virtual Human Friend is Ready"
        )

        welcome.setObjectName("homeText")
        welcome.setAlignment(Qt.AlignCenter)

        layout.addWidget(welcome)

        # ==========================
        # Start Button
        # ==========================

        self.start_btn = QPushButton("Start Zero Two")
        self.start_btn.setObjectName("startButton")

        layout.addWidget(self.start_btn)

        # ==========================
        # Status
        # ==========================

        self.status = QLabel("🟢 System Status : Online")
        self.status.setObjectName("systemStatus")
        self.status.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.status)

        self.start_btn.clicked.connect(
            self.start_clicked.emit
        )