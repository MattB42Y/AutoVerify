import sys
import pytesseract
from PIL import Image
from PyQt5.QtWidgets import (QApplication, QLabel, QPushButton, QFileDialog, QVBoxLayout, QWidget, QTextEdit)
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt

class OCRApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("OCR Tool")
        self.setGeometry(100, 100, 600, 400)
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()

        self.label = QLabel("Select an image to extract text:", self)
        self.label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.label)

        self.button = QPushButton("Select Image", self)
        self.button.clicked.connect(self.select_image)
        layout.addWidget(self.button)

        self.text_area = QTextEdit(self)
        layout.addWidget(self.text_area)

        self.setLayout(layout)

    def select_image(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Select Image", "", "Image Files (*.jpg *.png *.jpeg)")
        if file_path:
            self.label.setText(f"Selected: {file_path}")
            self.extract_text(file_path)

    def extract_text(self, file_path):
        try:
            image = Image.open(file_path)
            text = pytesseract.image_to_string(image)
            self.text_area.setText(text)
        except Exception as e:
            self.text_area.setText(f"Error: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = OCRApp()
    window.show()
    sys.exit(app.exec_())