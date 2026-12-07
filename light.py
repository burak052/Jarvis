from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPainter, QColor
import sys

class AlwaysOnTopDot(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Küçük nokta boyutu
        self.setFixedSize(20, 20)

        # Ekranın sağ alt köşesine taşı
        screen = QApplication.primaryScreen().geometry()
        self.move(screen.width() - 30, screen.height() - 30)

        self.visible = True

        self.show()

    def toggle(self):
        self.visible = not self.visible
        self.update()

    def paintEvent(self, event):
        if self.visible:
            painter = QPainter(self)
            painter.setBrush(QColor(0, 255, 0))  # yeşil
            painter.setPen(Qt.NoPen)
            painter.drawEllipse(0, 0, 20, 20)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dot = AlwaysOnTopDot()
    sys.exit(app.exec_())