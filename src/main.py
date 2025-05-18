import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QFont, QFontDatabase
from gui.windows import UI_SplashScreen 
from res import load_fonts, get_icon


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = UI_SplashScreen()
    window.setWindowIcon(get_icon("Talkboard_Icon.png"))
    
    window.show()

    # Load fonts globally
    fonts = load_fonts()
    print(fonts)
    if fonts:
        font_families = QFontDatabase.applicationFontFamilies(fonts[2])
        for font in font_families:
            print(font)
        app.setFont(QFont(font_families[0] if font_families else "Arial", 12))

    sys.exit(app.exec_())
