from PyQt6.QtWidgets import QApplication
from app.views.main_window import MainWindow

def main() -> int:
    app = QApplication([])

    main_window = MainWindow()
    main_window.show()

    return app.exec()


if __name__ == '__main__':
    main()