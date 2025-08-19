from PyQt6.QtWidgets import (QApplication, QWidget,
                              QPushButton, QLabel, 
                              QLineEdit, QSlider, 
                              QCheckBox, QVBoxLayout,
                              QHBoxLayout, QSpacerItem,
                              QSizePolicy
                              )
from PyQt6.QtCore import Qt
import pyperclip
import sys
from module import generate


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
    
        self.setWindowTitle('Pass gen')

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        title = QLabel('Password Generator')
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 20px; font-weight: bold")
        layout.addWidget(title)

        layout.addSpacerItem(QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed))


        first_row = QHBoxLayout()
        self.show_password = QLineEdit()
        self.show_password.setReadOnly(True)
        copy_btn = QPushButton("Copy")
        copy_btn.clicked.connect(self.copy_pass)
        first_row.addWidget(copy_btn)
        first_row.addWidget(self.show_password)
        layout.addLayout(first_row)

        second_row = QHBoxLayout()
        len_label = QLabel('Length:')
        self.len_range = QSlider(Qt.Orientation.Horizontal)
        self.len_range.setMinimum(10)
        self.len_range.setMaximum(20)

        self.len_value_label = QLabel(str(self.len_range.value()))
        self.len_range.valueChanged.connect(self.change_slider_value)

        second_row.addWidget(len_label)
        second_row.addWidget(self.len_range)
        second_row.addWidget(self.len_value_label)
        layout.addLayout(second_row)

        
        layout.addSpacerItem(QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed))

        first_row_check = QHBoxLayout()
        self.uppercase = QCheckBox("Uppercase")
        self.lowercase = QCheckBox("Lowercase")
        first_row_check.addWidget(self.uppercase)
        first_row_check.addWidget(self.lowercase)
        layout.addLayout(first_row_check)

        second_row_check = QHBoxLayout()
        self.digits = QCheckBox("Digits")
        self.symbols = QCheckBox("Symbols")
        second_row_check.addWidget(self.digits)
        second_row_check.addWidget(self.symbols)
        layout.addLayout(second_row_check)

        layout.addSpacerItem(QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed))

        gen_btn = QPushButton("Generate")
        gen_btn.clicked.connect(self.generate_pass)
        layout.addWidget(gen_btn)

        self.setLayout(layout)

    def change_slider_value(self, value):
        self.len_value_label.setText(str(value))

    def generate_pass(self):
        pass_range = self.len_range.value()
        use_uppercase = self.uppercase.isChecked()
        use_lowercase = self.lowercase.isChecked()
        use_digits = self.digits.isChecked()
        use_symbols = self.symbols.isChecked()

        password = generate(use_uppercase, use_lowercase, use_digits, use_symbols, pass_range)
        self.show_password.setText(password)

    def copy_pass(self):
        pass_text = self.show_password.text()
        pyperclip.copy(pass_text)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    app.exec()