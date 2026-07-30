from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QProgressBar,
    QComboBox,
    QFrame,
    QSizePolicy
)

from PySide6.QtCore import Qt


class LeftPanel(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("leftPanel")

        # Left Panel Width Fix
        self.setMinimumWidth(280)
        self.setMaximumWidth(300)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        # Logo
        logo = QLabel("ZERO TWO\nAI ASSISTANT")
        logo.setObjectName("logo")
        logo.setAlignment(Qt.AlignCenter)
        layout.addWidget(logo)

        # Status
        status = QLabel("🟢 Status : Online")
        status.setObjectName("statusLabel")
        layout.addWidget(status)

        # Trust Level
        trust_title = QLabel("TRUST LEVEL")
        trust_title.setObjectName("sectionTitle")
        layout.addWidget(trust_title)

        self.trust = QProgressBar()
        self.trust.setValue(87)
        self.trust.setTextVisible(True)
        self.trust.setMinimumHeight(25)
        layout.addWidget(self.trust)

        # Emotion
        emotion_title = QLabel("EMOTION")
        emotion_title.setObjectName("sectionTitle")
        layout.addWidget(emotion_title)

        self.emotion = QLabel("😊 Happy")
        layout.addWidget(self.emotion)

        # Language
        language_title = QLabel("LANGUAGE")
        language_title.setObjectName("sectionTitle")
        layout.addWidget(language_title)

        self.language = QComboBox()
        self.language.addItems([
            "Hindi",
            "English",
            "Japanese"
        ])
        self.language.setMinimumHeight(35)
        layout.addWidget(self.language)

        # Voice Mode
        voice_title = QLabel("VOICE MODE")
        voice_title.setObjectName("sectionTitle")
        layout.addWidget(voice_title)

        self.voice = QComboBox()
        self.voice.addItems([
            "Soft",
            "Normal",
            "Cute"
        ])
        self.voice.setMinimumHeight(35)
        layout.addWidget(self.voice)

        # Quick Actions
        action_title = QLabel("QUICK ACTIONS")
        action_title.setObjectName("sectionTitle")
        layout.addWidget(action_title)

        self.search_btn = QPushButton("🔍 Search")
        self.notes_btn = QPushButton("📝 Notes")
        self.files_btn = QPushButton("📁 Files")
        self.calc_btn = QPushButton("🧮 Calculator")

        buttons = [
            self.search_btn,
            self.notes_btn,
            self.files_btn,
            self.calc_btn
        ]

        for btn in buttons:
            btn.setMinimumHeight(40)
            btn.setSizePolicy(
                QSizePolicy.Expanding,
                QSizePolicy.Fixed
            )
            layout.addWidget(btn)

        # Divider
        spacer = QFrame()
        spacer.setFrameShape(QFrame.HLine)
        layout.addWidget(spacer)

        layout.addStretch()