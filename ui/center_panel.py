from pathlib import Path

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QGraphicsDropShadowEffect
)

from PySide6.QtCore import (
    Qt,
    QPropertyAnimation,
    QEasingCurve,
    QTimer
)

from PySide6.QtGui import (
    QPixmap,
    QColor
)


class CenterPanel(QWidget):

    def __init__(self):

        super().__init__()

        self.setObjectName("centerPanel")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        # ------------------------
        # Title
        # ------------------------

        title = QLabel("ZERO TWO")
        title.setObjectName("centerTitle")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # ------------------------
        # Avatar
        # ------------------------

        self.avatar = QLabel()
        self.avatar.setAlignment(Qt.AlignCenter)
        self.avatar.setObjectName("avatarLabel")
        self.avatar.setFixedSize(500, 650)

        folder = Path(__file__).parent.parent

        self.open_path = folder / "assets" / "avatar_open.png"
        self.closed_path = folder / "assets" / "avatar_closed.png"

        self.load_avatar(self.open_path)

        # ------------------------
        # Glow
        # ------------------------

        self.glow = QGraphicsDropShadowEffect()
        self.glow.setBlurRadius(45)
        self.glow.setOffset(0, 0)
        self.glow.setColor(QColor(255, 20, 180))

        self.avatar.setGraphicsEffect(self.glow)

        layout.addWidget(
            self.avatar,
            alignment=Qt.AlignCenter
        )

        # ------------------------
        # Status
        # ------------------------

        self.status = QLabel("💖 Zero Two is Online")
        self.status.setAlignment(Qt.AlignCenter)
        self.status.setObjectName("statusText")

        layout.addWidget(self.status)

        layout.addStretch()

        self.talking_animation = None

        self.start_animation()
        self.start_breathing()
        self.start_blink()

    # ------------------------
    # Load Avatar
    # ------------------------

    def load_avatar(self, path):

        pixmap = QPixmap(str(path))

        if pixmap.isNull():
            self.avatar.setText("Avatar Not Found")
            return

        self.avatar.setPixmap(
            pixmap.scaled(
                self.avatar.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

    # ------------------------
    # Fade
    # ------------------------

    def start_animation(self):

        self.animation = QPropertyAnimation(
            self.avatar,
            b"windowOpacity"
        )

        self.animation.setDuration(1500)
        self.animation.setStartValue(0.2)
        self.animation.setEndValue(1.0)

        self.animation.start()

    # ------------------------
    # Breathing
    # ------------------------

    def start_breathing(self):

        self.breath = QPropertyAnimation(
            self.avatar,
            b"windowOpacity"
        )

        self.breath.setDuration(3000)
        self.breath.setStartValue(0.85)
        self.breath.setEndValue(1.0)
        self.breath.setLoopCount(-1)
        self.breath.setEasingCurve(QEasingCurve.InOutSine)

        self.breath.start()

    # ------------------------
    # Blink
    # ------------------------

    def start_blink(self):

        self.blink_timer = QTimer(self)
        self.blink_timer.timeout.connect(self.blink)
        self.blink_timer.start(3500)

    def blink(self):

        self.load_avatar(self.closed_path)

        QTimer.singleShot(
            120,
            lambda: self.load_avatar(self.open_path)
        )

    # ------------------------
    # Talking
    # ------------------------

    def start_talking(self):

        self.talking_animation = QPropertyAnimation(
            self.avatar,
            b"maximumHeight"
        )

        self.talking_animation.setDuration(250)
        self.talking_animation.setStartValue(650)
        self.talking_animation.setEndValue(665)
        self.talking_animation.setLoopCount(-1)
        self.talking_animation.setEasingCurve(
            QEasingCurve.InOutSine
        )

        self.talking_animation.start()

        self.status.setText(
            "💬 Zero Two is Talking..."
        )

    def stop_talking(self):

        if self.talking_animation:
            self.talking_animation.stop()

        self.avatar.setMaximumHeight(650)

        self.status.setText(
            "💖 Zero Two is Online"
        )