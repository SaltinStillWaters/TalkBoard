from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout

def load_stylesheet(filename):
    with open(filename, "r") as file:
        return file.read()

# def load_fontstyle(fontname):
#     pass