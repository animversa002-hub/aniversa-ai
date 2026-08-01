from PySide6.QtWidgets import QWidget,QVBoxLayout,QLabel,QLineEdit,QPushButton,QMessageBox
import json,os

class SignupWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sign Up")
        self.resize(400,320)
        self.setStyleSheet("QWidget{background:#111;color:white;} QPushButton{background:#ff4fa3;color:black;padding:8px;} QLineEdit{background:#222;color:white;border:1px solid #ff4fa3;padding:6px;}")
        l=QVBoxLayout(self)
        l.addWidget(QLabel("Create Account"))
        self.u=QLineEdit(); self.u.setPlaceholderText("Username")
        self.e=QLineEdit(); self.e.setPlaceholderText("Email")
        self.p=QLineEdit(); self.p.setPlaceholderText("Password"); self.p.setEchoMode(QLineEdit.Password)
        b=QPushButton("Create Account"); b.clicked.connect(self.save)
        l.addWidget(self.u); l.addWidget(self.e); l.addWidget(self.p); l.addWidget(b)

    def save(self):
        os.makedirs("data",exist_ok=True)
        with open("data/account.json","w",encoding="utf-8") as f:
            json.dump({"username":self.u.text(),"email":self.e.text(),"password":self.p.text()},f,indent=4)
        QMessageBox.information(self,"Success","Account created.")
        self.close()
