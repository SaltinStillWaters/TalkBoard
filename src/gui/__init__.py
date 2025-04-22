from .main_window import UI_MainWindow
def load_stylesheet(filename):
    """
        This function reads and returns the stylesheet (.qss) inside the styles folder.
    """

    with open(filename, "r") as file:
        return file.read()