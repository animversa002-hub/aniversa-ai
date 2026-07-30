from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout,
    QHBoxLayout
)

from PySide6.QtCore import Qt


class MessageBubble(QFrame):

    def __init__(self, sender, message, time_text="", is_user=False):
        super().__init__()

        self.setObjectName("messageBubble")

        outer = QHBoxLayout(self)
        outer.setContentsMargins(10, 5, 10, 5)

        bubble = QFrame()
        bubble.setMaximumWidth(260)

        if is_user:
            bubble.setObjectName("userBubble")
            outer.addStretch()
            outer.addWidget(bubble)
        else:
            bubble.setObjectName("botBubble")
            outer.addWidget(bubble)
            outer.addStretch()

        layout = QVBoxLayout(bubble)
        layout.setContentsMargins(12, 10, 12, 10)

        # Sender
        name = QLabel(sender)
        name.setObjectName("bubbleName")
        layout.addWidget(name)

        # Message
        text = QLabel(message)
        text.setWordWrap(True)
        text.setObjectName("bubbleText")
        layout.addWidget(text)

        # Time
        time = QLabel(time_text)
        time.setAlignment(Qt.AlignRight)
        time.setObjectName("bubbleTime")
        layout.addWidget(time)