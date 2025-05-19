import sys
<<<<<<< HEAD

from PyQt5.QtWidgets import QApplication
from gui.windows.win_splash_screen import UI_SplashScreen #UI_WindowManager
=======
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QFont, QFontDatabase
from gui.windows import UI_SplashScreen 
from res import load_fonts, get_icon, set_font_family
>>>>>>> GUI_ReloadingBoards


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = UI_SplashScreen()
<<<<<<< HEAD
    #window.setWindowIcon(get_icon("Talkboard_Icon.png"))
=======
    window.setWindowIcon(get_icon("Talkboard_Icon.png"))
>>>>>>> GUI_ReloadingBoards
    window.show()
    app.processEvents()    

    # Load fonts globally
    fonts = load_fonts()

    if fonts:
        font_families = QFontDatabase.applicationFontFamilies(fonts[2])
        print(font_families)
        if font_families:
            set_font_family(font_families[0])

    sys.exit(app.exec_())
