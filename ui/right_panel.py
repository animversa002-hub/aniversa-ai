from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QProgressBar,
    QFrame
)

from PySide6.QtCore import Qt


class RightPanel(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("rightPanel")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(15)

        # ==========================
        # System Information
        # ==========================

        title = QLabel("SYSTEM STATUS")
        title.setObjectName("panelTitle")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # ==========================
        # CPU
        # ==========================

        cpu_label = QLabel("CPU")
        cpu_label.setObjectName("sectionTitle")
        layout.addWidget(cpu_label)

        self.cpu = QProgressBar()
        self.cpu.setValue(28)
        layout.addWidget(self.cpu)

        # ==========================
        # RAM
        # ==========================

        ram_label = QLabel("RAM")
        ram_label.setObjectName("sectionTitle")
        layout.addWidget(ram_label)

        self.ram = QProgressBar()
        self.ram.setValue(52)
        layout.addWidget(self.ram)

        # ==========================
        # Internet
        # ==========================

        internet = QLabel("🌐 Internet : Connected")
        internet.setObjectName("infoLabel")
        layout.addWidget(internet)

        # ==========================
        # AI Status
        # ==========================

        ai = QLabel("🤖 Zero Two : Online")
        ai.setObjectName("infoLabel")
        layout.addWidget(ai)

        # ==========================
        # Emotion
        # ==========================

        emotion = QLabel("💖 Emotion : Happy")
        emotion.setObjectName("infoLabel")
        layout.addWidget(emotion)

        # ==========================
        # Divider
        # ==========================

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        layout.addWidget(line)

        # ==========================
        # AnimVerse
        # ==========================

        world = QLabel("ANIMVERSE")
        world.setObjectName("panelTitle")
        world.setAlignment(Qt.AlignCenter)
        layout.addWidget(world)

        city = QLabel("🏙 Current City\nNeo Sakura")
        city.setAlignment(Qt.AlignCenter)
        city.setObjectName("infoLabel")
        layout.addWidget(city)

        weather = QLabel("🌤 Weather\nClear Sky")
        weather.setAlignment(Qt.AlignCenter)
        weather.setObjectName("infoLabel")
        layout.addWidget(weather)

        time = QLabel("🕒 Time\n12:00")
        time.setAlignment(Qt.AlignCenter)
        time.setObjectName("infoLabel")
        layout.addWidget(time)

        layout.addStretch()