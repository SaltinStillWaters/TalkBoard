import os
import sys

from pathlib import Path
from PyQt5.QtWidgets import QGraphicsDropShadowEffect
from PyQt5.QtGui import QColor

root_dir = Path(sys._MEIPASS) if hasattr(sys, 'frozen') else None

def load_stylesheet(style_name="general.qss"):
    """
        This function looks and returns the stylesheet (.qss) inside the styles folder.
    """
    if root_dir is None:
        style_path = Path(__file__).resolve().parent / style_name
    else:
        style_path = root_dir / "gui" / "styles" / style_name
    
    with style_path.open("r") as style_file:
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