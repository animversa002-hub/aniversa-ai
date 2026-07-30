from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QLabel,
    QPushButton
)

from PySide6.QtCore import Qt


class TopBar(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("topBar")
        self.setFixedHeight(60)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 10, 20, 10)
        layout.setSpacing(15)

        # Logo
        logo = QLabel("ZERO TWO AI")
        logo.setObjectName("topLogo")
        layout.addWidget(logo)

        layout.addStretch()

        # Navigation Buttons
        self.home_btn = QPushButton("🏠 Home")
        self.chat_btn = QPushButton("💬 Chat")
        self.system_btn = QPushButton("⚙ System")
        self.world_btn = QPushButton("🌍 AnimVerse")
        self.settings_btn = QPushButton("⚙ Settings")

        buttons = [
            self.home_btn,
            self.chat_btn,
            self.system_btn,
            self.world_btn,
            self.settings_btn
        ]

        for btn in buttons:
            btn.setObjectName("navButton")
            btn.setCursor(Qt.PointingHandCursor)
            layout.addWidget(btn)

        layout.addStretch()

        # Time
        self.time_label = QLabel("12:30 PM")
        self.time_label.setObjectName("timeLabel")
        layout.addWidget(self.time_label)