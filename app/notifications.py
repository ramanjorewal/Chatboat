import platform


def notify(title, message):
    try:
        if platform.system() == "Windows":
            from win10toast import ToastNotifier

            ToastNotifier().show_toast(title, message)
        elif platform.system() == "Darwin":
            import pync

            pync.notify(message, title=title)
        else:
            print(f"{title}: {message}")
    except Exception as e:
        print(f"Notification error: {e}")
