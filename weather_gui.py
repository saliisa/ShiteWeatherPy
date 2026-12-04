import sys
from weather_api import get_weather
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
    weather = get_weather("oulu")
    label.setText(
        f"City: {weather['city']}\n"
        f"Temp: {round(weather['temperature'], 2)}°C\n"
        f"Humidity: {weather['humidity']}%"
    )

button.clicked.connect(update_weather)

layout = QVBoxLayout()
layout.addWidget(label)
layout.addWidget(button)
window.setLayout(layout)

window.show()

sys.exit(app.exec()) #keeps the application running