from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QLabel,
    QPushButton
)

from PySide6.QtCore import Qt, Signal


class BottomPanel(QWidget):

    # Signals for MainWindow connection
    mic_clicked = Signal()
    speaker_clicked = Signal()
    camera_clicked = Signal()
    theme_clicked = Signal()
    power_clicked = Signal()


    def __init__(self):
        super().__init__()

        self.setObjectName("bottomPanel")
        self.setFixedHeight(80)


        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 10, 20, 10)
        layout.setSpacing(20)


        # AI Name
        ai_name = QLabel("🌸 Zero Two AI")
        ai_name.setObjectName("bottomTitle")
        layout.addWidget(ai_name)


        layout.addStretch()


        # Buttons
        self.mic_btn = QPushButton("🎤 Mic")
        self.speaker_btn = QPushButton("🔊 Speaker")
        self.camera_btn = QPushButton("📷 Camera")
        self.theme_btn = QPushButton("🎨 Theme")
        self.power_btn = QPushButton("⏻ Power")


        buttons = [
            self.mic_btn,
            self.speaker_btn,
            self.camera_btn,
            self.theme_btn,
            self.power_btn
        ]


        for btn in buttons:
            btn.setObjectName("bottomButton")
            btn.setCursor(Qt.PointingHandCursor)
            layout.addWidget(btn)


        # Button Connections
        self.mic_btn.clicked.connect(self.mic_clicked.emit)

        self.speaker_btn.clicked.connect(
            self.speaker_clicked.emit
        )

        self.camera_btn.clicked.connect(
            self.camera_clicked.emit
        )

        self.theme_btn.clicked.connect(
            self.theme_clicked.emit
        )

        self.power_btn.clicked.connect(
            self.power_clicked.emit
        )