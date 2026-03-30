import sys
import math
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtCore import Qt, QTimer, QRect
from PyQt6.QtGui import QPainter, QColor, QFont, QLinearGradient


class HelloWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hello World")
        self.setFixedSize(500, 300)
        self.tick = 0
        self.particles = [
            {"x": 250, "y": 150, "vx": (i % 7 - 3) * 1.5, "vy": (i % 5 - 2) * 1.5, "life": i * 17 % 100}
            for i in range(40)
        ]

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)

    def update_frame(self):
        self.tick += 1
        for p in self.particles:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["life"] += 2
            if p["life"] > 100 or p["x"] < 0 or p["x"] > 500 or p["y"] < 0 or p["y"] > 300:
                p["x"] = 250 + math.cos(self.tick * 0.1) * 30
                p["y"] = 150 + math.sin(self.tick * 0.1) * 20
                angle = (self.tick * 37) % 360
                speed = 2 + (self.tick % 3)
                p["vx"] = math.cos(math.radians(angle)) * speed
                p["vy"] = math.sin(math.radians(angle)) * speed
                p["life"] = 0
        self.update()

    def paintEvent(self, _):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Animated gradient background
        hue = self.tick * 2 % 360
        c1 = QColor.fromHsv(hue, 200, 40)
        c2 = QColor.fromHsv((hue + 120) % 360, 200, 60)
        grad = QLinearGradient(0, 0, 500, 300)
        grad.setColorAt(0, c1)
        grad.setColorAt(1, c2)
        painter.fillRect(self.rect(), grad)

        # Particles
        for p in self.particles:
            alpha = int(255 * (1 - p["life"] / 100))
            color = QColor.fromHsv((hue + int(p["x"])) % 360, 255, 255, alpha)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(color)
            radius = 4 * (1 - p["life"] / 100) + 1
            painter.drawEllipse(int(p["x"]), int(p["y"]), int(radius * 2), int(radius * 2))

        # Pulsing + bouncing text
        scale = 1.0 + 0.08 * math.sin(self.tick * 0.15)
        font_size = int(48 * scale)
        offset_y = int(10 * math.sin(self.tick * 0.1))

        font = QFont("Arial", font_size, QFont.Weight.Bold)
        painter.setFont(font)

        text = "Hello, World!"
        # Shadow
        painter.setPen(QColor(0, 0, 0, 100))
        painter.drawText(QRect(4, 4 + offset_y, 500, 300), Qt.AlignmentFlag.AlignCenter, text)

        # Rainbow text
        text_hue = (self.tick * 4) % 360
        painter.setPen(QColor.fromHsv(text_hue, 255, 255))
        painter.drawText(QRect(0, offset_y, 500, 300), Qt.AlignmentFlag.AlignCenter, text)


app = QApplication(sys.argv)
window = HelloWindow()
window.show()
sys.exit(app.exec())
