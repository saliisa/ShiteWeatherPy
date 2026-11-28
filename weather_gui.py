import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout
app = QApplication(sys.argv)

window = QWidget()

label = QLabel("Weather Loading...", parent=window)
#label.move(100,100)
window.setWindowTitle("Weather Dashboard")
window.resize(400,300)

button = QPushButton("Refresh", parent=window)
#button.move(100,150)

def update_weather():
    label.setText("Temperature 5 C")

button.clicked.connect(update_weather)

layout = QVBoxLayout()
layout.addWidget(label)
layout.addWidget(button)
window.setLayout(layout)

window.show()

sys.exit(app.exec()) #keeps the application running