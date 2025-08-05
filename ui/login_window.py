from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLineEdit,
    QPushButton,
    QLabel,
    QMessageBox,
)
from app.user import create_user, authenticate_user


class LoginWindow(QWidget):
    def __init__(self, on_login):
        super().__init__()
        self.on_login = on_login
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Login")
        self.layout = QVBoxLayout()
        self.user = QLineEdit()
        self.user.setPlaceholderText("Username")
        self.email = QLineEdit()
        self.email.setPlaceholderText("Email")
        self.pw = QLineEdit()
        self.pw.setPlaceholderText("Password")
        self.pw.setEchoMode(QLineEdit.EchoMode.Password)
        self.login_btn = QPushButton("Login")
        self.signup_btn = QPushButton("Sign Up")
        self.login_btn.clicked.connect(self.login)
        self.signup_btn.clicked.connect(self.signup)
        self.layout.addWidget(QLabel("Username:"))
        self.layout.addWidget(self.user)
        self.layout.addWidget(QLabel("Email:"))
        self.layout.addWidget(self.email)
        self.layout.addWidget(QLabel("Password:"))
        self.layout.addWidget(self.pw)
        self.layout.addWidget(self.login_btn)
        self.layout.addWidget(self.signup_btn)
        self.setLayout(self.layout)
        self.resize(300, 200)

    def login(self):
        username = self.user.text().strip()
        password = self.pw.text().strip()
        user = authenticate_user(username, password)
        if user:
            self.on_login(user)
            self.close()
        else:
            QMessageBox.warning(self, "Login Failed", "Invalid username or password")

    def signup(self):
        username = self.user.text().strip()
        email = self.email.text().strip()
        password = self.pw.text().strip()
        create_user(username, email, password)
        QMessageBox.information(self, "Sign Up", "User created! Please log in.")
