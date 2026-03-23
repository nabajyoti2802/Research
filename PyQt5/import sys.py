import sys
import random
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QPushButton, QGridLayout, QVBoxLayout,
    QHBoxLayout, QLabel, QSpinBox, QMessageBox
)


class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("4x4 Grid (Detector Mode)")
        self.setGeometry(200, 200, 400, 500)

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)

        # 🔘 Main ON/OFF
        self.toggle_button = QPushButton("OFF")
        self.toggle_button.setCheckable(True)
        self.toggle_button.setFixedHeight(40)
        main_layout.addWidget(self.toggle_button)

        # 🎛 Filter controls
        filter_layout = QHBoxLayout()

        self.filter_toggle = QPushButton("Filter OFF")
        self.filter_toggle.setCheckable(True)

        self.label = QLabel("Threshold:")
        self.spinbox = QSpinBox()
        self.spinbox.setRange(0, 9)

        filter_layout.addWidget(self.filter_toggle)
        filter_layout.addWidget(self.label)
        filter_layout.addWidget(self.spinbox)

        main_layout.addLayout(filter_layout)

        # 🔲 Grid
        self.grid_layout = QGridLayout()
        main_layout.addLayout(self.grid_layout)

        self.buttons = []

        for i in range(4):
            for j in range(4):
                btn = QPushButton("")
                btn.setFixedSize(80, 80)
                self.grid_layout.addWidget(btn, i, j)
                self.buttons.append(btn)

        # Connections
        self.toggle_button.clicked.connect(self.update_grid)
        self.filter_toggle.clicked.connect(self.handle_filter_click)

    # 🚨 Handle filter safely
    def handle_filter_click(self):
        if not self.toggle_button.isChecked():
            # Show warning popup
            msg = QMessageBox()
            msg.setIcon(QMessageBox.Warning)
            msg.setText("Make the detector ON first")
            msg.setWindowTitle("Warning")
            msg.exec_()

            # Reset filter button back to OFF
            self.filter_toggle.setChecked(False)
            self.filter_toggle.setText("Filter OFF")
            return

        # If allowed → update grid
        self.update_grid()

    # 🎯 Core logic
    def update_grid(self):
        main_on = self.toggle_button.isChecked()
        filter_on = self.filter_toggle.isChecked()

        # Update labels
        self.toggle_button.setText("ON" if main_on else "OFF")
        self.filter_toggle.setText("Filter ON" if filter_on else "Filter OFF")

        if main_on and filter_on:
            threshold = self.spinbox.value()

            for btn in self.buttons:
                num = random.randint(threshold, 9)
                btn.setText(str(num))
        else:
            for btn in self.buttons:
                btn.setText("")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec_())