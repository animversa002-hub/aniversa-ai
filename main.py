import sys
import os
from pathlib import Path

from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow


def main():
    # Project root
    project_root = Path(__file__).resolve().parent
    os.chdir(project_root)

    print("=" * 50)
    print("Project Root :", project_root)
    print("Assets Exists :", (project_root / "assets").exists())
    print("Avatar Exists :", (project_root / "assets" / "avatar.png").exists())
    print("Logo Exists   :", (project_root / "assets" / "logo.png").exists())

    print("\nFiles inside assets folder:")

    assets = project_root / "assets"

    if assets.exists():
        for file in assets.iterdir():
            print(" -", file.name)
    else:
        print("Assets folder not found!")

    print("=" * 50)

    app = QApplication(sys.argv)

    # Load Theme
    theme = project_root / "ui" / "theme.qss"

    if theme.exists():
        with open(theme, "r", encoding="utf-8") as file:
            app.setStyleSheet(file.read())
    else:
        print("Warning: theme.qss not found!")

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()