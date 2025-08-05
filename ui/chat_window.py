import sys
import threading
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLineEdit,
    QPushButton,
    QPlainTextEdit,
    QLabel,
)
from app.main import get_answer
from app.notifications import notify


class ChatApp(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Private RAG Chatbot")
        self.layout = QVBoxLayout()
        self.log = QPlainTextEdit(readOnly=True)
        self.msg = QLineEdit()
        self.send_btn = QPushButton("Send")
        self.send_btn.clicked.connect(self.on_send)
        self.layout.addWidget(
            QLabel(f'Logged in as: {self.user.get("username", "anonymous")}')
        )
        self.layout.addWidget(QLabel("Chat History:"))
        self.layout.addWidget(self.log)
        self.layout.addWidget(QLabel("Your message:"))
        self.layout.addWidget(self.msg)
        self.layout.addWidget(self.send_btn)
        self.setLayout(self.layout)
        self.resize(600, 400)

    def on_send(self):
        text = self.msg.text().strip()
        if not text:
            return
        self.log.appendPlainText(f"You: {text}\n")
        self.msg.clear()
        threading.Thread(target=self.handle_query, args=(text,)).start()

    def handle_query(self, q):
        ans, sources = get_answer(q)
        self.log.appendPlainText(f"Bot: {ans}\n")
        notify("RAG Chatbot", "Answer ready")
