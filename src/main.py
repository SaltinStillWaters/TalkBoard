import sys
from gui.windows.win_main_window import UI_WindowManager
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QFont, QFontDatabase
from res import load_fonts, get_icon, set_font_family

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = UI_WindowManager()
    window.setWindowIcon(get_icon("Talkboard_Icon.png"))
    window.show()
    #app.processEvents()    

    # Load fonts globally
    fonts = load_fonts()

    if fonts:
        font_families = QFontDatabase.applicationFontFamilies(fonts[2])
        print(font_families)
        if font_families:
            set_font_family(font_families[0])

    sys.exit(app.exec_())