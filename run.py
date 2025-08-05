import sys
from PyQt6.QtWidgets import QApplication
from ui.login_window import LoginWindow
from ui.chat_window import ChatWindow


def main():
    app = QApplication(sys.argv)
    login = LoginWindow()
    if login.exec() == 1:
        user_profile = login.get_user_profile()
        chat = ChatWindow(user_profile)
        chat.show()
        sys.exit(app.exec())
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()
