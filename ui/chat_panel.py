from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTextEdit,
    QLineEdit,
    QPushButton
)


class ChatPanel(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Zero Two Chat")

        layout = QVBoxLayout()

        # Chat display
        self.chat = QTextEdit()
        self.chat.setReadOnly(True)

        # User input
        self.input = QLineEdit()
        self.input.setPlaceholderText("Type message to Zero Two...")

        # Send button
        self.send = QPushButton("Send")

        # Voice start button
        self.voice_start = QPushButton("🎤 Voice Start")

        # Voice stop button
        self.voice_stop = QPushButton("⏹ Voice Stop")


        # Add widgets
        layout.addWidget(self.chat)
        layout.addWidget(self.input)
        layout.addWidget(self.send)
        layout.addWidget(self.voice_start)
        layout.addWidget(self.voice_stop)

        self.setLayout(layout)


    def add_message(self, sender, message):
        self.chat.append(f"{sender}: {message}")