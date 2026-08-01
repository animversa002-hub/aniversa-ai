from PySide6.QtWidgets import *
from PySide6.QtCore import Qt

from ui.top_bar import TopBar
from ui.left_panel import LeftPanel
from ui.center_panel import CenterPanel
from ui.home_panel import HomePanel
from ui.chat_panel import ChatPanel
from ui.right_panel import RightPanel
from ui.bottom_panel import BottomPanel
from ui.settings import SettingsWindow

from core.brain import ZeroTwoBrain


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Zero Two AI")

        self.setWindowFlags(
            Qt.Window
            | Qt.WindowMinimizeButtonHint
            | Qt.WindowMaximizeButtonHint
            | Qt.WindowCloseButtonHint
        )

        screen = self.screen().availableGeometry()

        w, h = 1200, 720

        self.resize(w, h)

        self.move(
            (screen.width() - w) // 2,
            (screen.height() - h) // 2
        )

        # ==========================
        # Central Widget
        # ==========================

        central = QWidget()
        self.setCentralWidget(central)

        main = QVBoxLayout(central)
        main.setContentsMargins(8, 8, 8, 8)
        main.setSpacing(8)

        # ==========================
        # Brain
        # ==========================

        self.brain = ZeroTwoBrain()

        # ==========================
        # Top Bar
        # ==========================

        self.top_bar = TopBar()
        self.top_bar.setFixedHeight(60)

        main.addWidget(self.top_bar)

        # ==========================
        # Pages
        # ==========================

        self.stack = QStackedWidget()

        main.addWidget(self.stack, 1)

        # --------------------------
        # Home Page
        # --------------------------

        self.home_panel = HomePanel()

        self.stack.addWidget(self.home_panel)

        # --------------------------
        # Main Page
        # --------------------------

        page = QWidget()

        row = QHBoxLayout(page)

        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(8)

        self.left_panel = LeftPanel()
        self.left_panel.setFixedWidth(200)

        self.center_panel = CenterPanel()

        self.chat_panel = ChatPanel()
        self.chat_panel.setFixedWidth(280)

        self.right_panel = RightPanel()
        self.right_panel.setFixedWidth(200)

        row.addWidget(self.left_panel)
        row.addWidget(self.center_panel, 1)
        row.addWidget(self.chat_panel)
        row.addWidget(self.right_panel)

        self.stack.addWidget(page)

        # ==========================
        # Bottom Panel
        # ==========================

        self.bottom_panel = BottomPanel()
        self.bottom_panel.setFixedHeight(70)

        main.addWidget(self.bottom_panel)

        # ==========================
        # Connections
        # ==========================

        self.home_panel.start_clicked.connect(
            self.start_zero_two
        )

        self.chat_panel.send.clicked.connect(
            self.send_message
        )

        self.chat_panel.voice_start.clicked.connect(
            self.center_panel.start_talking
        )

        self.chat_panel.voice_stop.clicked.connect(
            self.center_panel.stop_talking
        )

        # Settings Button
        self.top_bar.settings_btn.clicked.connect(
            self.open_settings
        )

        # ==========================
        # Startup
        # ==========================

        self.stack.setCurrentWidget(self.home_panel)

        self.top_bar.hide()
        self.bottom_panel.hide()

    # =========================================
    # Start Zero Two
    # =========================================

    def start_zero_two(self):

        self.stack.setCurrentIndex(1)

        self.top_bar.show()
        self.bottom_panel.show()

        self.center_panel.start_animation()

    # =========================================
    # Chat
    # =========================================

    def send_message(self):

        message = self.chat_panel.input.text()

        if message.strip() == "":
            return

        self.chat_panel.add_message(
            "Hiro",
            message
        )

        self.chat_panel.input.clear()

        reply = self.brain.think(message)

        self.chat_panel.add_message(
            "Zero Two",
            reply
        )

    # =========================================
    # Settings
    # =========================================

    def open_settings(self):

        if not hasattr(self, "settings_window"):
            self.settings_window = SettingsWindow()

        self.settings_window.show()
        self.settings_window.raise_()
        self.settings_window.activateWindow()