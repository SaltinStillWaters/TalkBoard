import os
from PyQt5.QtGui import QIcon, QPixmap, QFontDatabase, QFont
from PyQt5 import QtCore
import json
import sys
from pathlib import Path

# Base directory for all resources files
root_dir = Path(sys._MEIPASS) if hasattr(sys, 'frozen') else None
BASE_PATH = Path(__file__).resolve().parent if root_dir is None else root_dir / "res"

_font_family = "Arial"  # Default fallback


def get_icon(filename):
    """
    Load an icon from the icons directory.
    
    Args:
        filename (str): The name of the icon file (e.g., "save.png").
    
    Returns:
        QIcon: The loaded QIcon object.
    """
    icon_path = os.path.join(BASE_PATH, "icons", filename)
    if not os.path.exists(icon_path):
        raise FileNotFoundError(f"Icon '{filename}' not found in 'res/icons'.")
    return QIcon(icon_path)

def get_pixmap(filename):
    """
    Load an image as a QPixmap from the images directory.
    
    Args:
        filename (str): The name of the image file (e.g., "logo.png").
    
    Returns:
        QPixmap: The loaded QPixmap object.
    """
    image_path = os.path.join(BASE_PATH, "images", filename)
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image '{filename}' not found in 'res/images'.")
    return QPixmap(image_path)

def set_iconSize(width, length):
    """
    Change the size of the icon
    
    Args:
        width & length: the new size of the image.
    
    Returns:
        QtCore.QSize: The new size or dimension
    """
    return QtCore.QSize(width, length)

def load_fonts():
    """
    Loads all font files (.otf, .ttf) from the 'fonts' directory.
    
    Returns:
        font_ids: The list that contains the fonts.
    """
        
    fonts_dir = os.path.join(BASE_PATH, "fonts")
    
    if not os.path.exists(fonts_dir):
        raise FileNotFoundError(f"Fonts directory '{fonts_dir}' not found.")

    # Get all .otf and .ttf files in the directory
    font_files = [f for f in os.listdir(fonts_dir) if f.lower().endswith(('.otf', '.ttf'))]
    
    if not font_files:
        raise FileNotFoundError("No font files found in the 'fonts' directory.")

    font_ids = []
    for font_file in font_files:
        font_path = os.path.join(fonts_dir, font_file)
        font_id = QFontDatabase.addApplicationFont(font_path)
        
        if font_id == -1:
            print(f"⚠️ Warning: Failed to load font '{font_file}'")
        else:
            font_ids.append(font_id)

    return font_ids  # List of loaded font IDs

def set_font_family(family: str):
    global _font_family
    _font_family = family

def get_font(size=15, bold=False, italic=False):
    font = QFont(_font_family, size)
    font.setBold(bold)
    font.setItalic(italic)
    return font


def load_json(filename):
    """
    Load a JSON file from the res directory.
    
    Args:
        filename (str): The name of the JSON file (e.g., "settings.json").
    
    Returns:
        dict: Parsed JSON data as a dictionary.
    """
    json_path = os.path.join(BASE_PATH, filename)
    if not os.path.exists(json_path):
        raise FileNotFoundError(f"JSON file '{filename}' not found in 'res'.")
    with open(json_path, "r") as f:
        return json.load(f)

__all__ = ["get_icon", "get_pixmap", "set_iconSize", "load_fonts", "load_json"]
