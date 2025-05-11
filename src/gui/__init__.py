from .main_window import UI_MainWindow
from .board import UI_BoardWindow

def load_stylesheet(filename):
    """
        This function reads and returns the stylesheet (.qss) inside the styles folder.
    """

    with open(filename, "r") as file:
        return file.read()