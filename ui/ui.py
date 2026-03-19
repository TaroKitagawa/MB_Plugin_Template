from PySide6.QtWidgets import QMainWindow, QPushButton, QWidget, QVBoxLayout
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Main Application")
        self.setGeometry(100, 100, 400, 300)

        self._setup_dark_mode()
        self._create_widgets()

    def _setup_dark_mode(self):
        """ダークモードのスタイルシート設定"""
        dark_stylesheet = """
            QMainWindow {
                background-color: #2b2b2b;
            }
            QPushButton {
                background-color: #404040;
                color: #ffffff;
                border: 1px solid #505050;
                padding: 8px;
                border-radius: 4px;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #505050;
            }
            QPushButton:pressed {
                background-color: #303030;
            }
        """
        self.setStyleSheet(dark_stylesheet)

    def _create_widgets(self):
        """ウィジェットの作成"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        button = QPushButton("Click me!")
        button.setFont(QFont("Arial", 12))
        button.setMinimumSize(150, 50)
        button.clicked.connect(self._on_button_click)

        layout.addWidget(button)
        central_widget.setLayout(layout)

    def _on_button_click(self):
        """ボタンクリック時の処理"""
        print("Button clicked!")
