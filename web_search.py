from googleapiclient.discovery import build
import config
from PyQt6.QtWidgets import QApplication, QWidget
import sys


def web_search(q: str, num=3):
    service = build("customsearch", "v1", developerKey=config.GOOGLE_API_KEY)
    res = service.cse().list(q=q, cx=config.GOOGLE_CX, num=num).execute()
    items = res.get("items", [])
    return [(it["title"], it["link"], it["snippet"]) for it in items]


app = QApplication(sys.argv)
win = QWidget()
win.setWindowTitle("Test Window")
win.resize(300, 200)
win.show()
sys.exit(app.exec())
