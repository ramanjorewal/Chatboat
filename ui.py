import sys
import threading
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QPlainTextEdit, QLabel
import main
# Notifications
try:
    from win10toast import ToastNotifier; notifier = ToastNotifier()
except:
    notifier = None
try:
    import pync
except:
    pync = None

class ChatApp(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Private RAG Chatbot')
        self.layout = QVBoxLayout()
        self.log = QPlainTextEdit(readOnly=True)
        self.msg = QLineEdit()
        self.send_btn = QPushButton('Send')
        self.send_btn.clicked.connect(self.on_send)
        self.layout.addWidget(QLabel('Chat History:'))
        self.layout.addWidget(self.log)
        self.layout.addWidget(QLabel('Your message:'))
        self.layout.addWidget(self.msg)
        self.layout.addWidget(self.send_btn)
        self.setLayout(self.layout)
        self.resize(600, 400)

    def on_send(self):
        text = self.msg.text().strip()
        if not text:
            return
        self.log.appendPlainText(f'You: {text}\n')
        self.msg.clear()
        threading.Thread(target=self.handle_query, args=(text,)).start()

    def handle_query(self, q):
        ans, sources = main.get_answer(q)
        self.log.appendPlainText(f'Bot: {ans}\n')
        if notifier:
            notifier.show_toast('RAG Chatbot', 'Answer ready')
        elif pync:
            pync.notify('Answer ready', title='RAG Chatbot')

if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = ChatApp()
    win.show()
    sys.exit(app.exec())
