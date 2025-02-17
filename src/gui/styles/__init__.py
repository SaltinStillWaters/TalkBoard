import os

from PyQt5.QtWidgets import QGraphicsDropShadowEffect
from PyQt5.QtGui import QColor

def load_stylesheet(style_name="general.qss"):
    """
        This function looks and returns the stylesheet (.qss) inside the styles folder.
    """
    
    style_path = os.path.join(os.path.dirname(__file__), style_name)
    with open(style_path, "r") as style_file:
        return style_file.read()

def add_frameShadow(radius, xOff, yOff, r, g, b, a):
    """
        This function creates a property to help an object to have box-shadow effects.
    """

    # Shadow effect
    shadow = QGraphicsDropShadowEffect()
    shadow.setBlurRadius(radius)  # Blur strength
    shadow.setOffset(xOff, yOff)  # Shadow position
    shadow.setColor(QColor(r, g, b, a))  # Shadow color with transparency

    return shadow