import sys, os

# from linker.link import *
# sys.exit(1)

import initializer #Important! Initializes the models

from PyQt5.QtWidgets import QApplication
from gui.windows import UI_SplashScreen #UI_WindowManager


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = UI_SplashScreen()
    #window.setWindowIcon(get_icon("Talkboard_Icon.png"))
    
    window.show()

    # Load fonts globally
    # fonts = load_fonts()
    # if fonts:
    #     font_families = QFontDatabase.applicationFontFamilies(fonts[0])
    #     app.setFont(QFont(font_families[0] if font_families else "Arial", 12))

    sys.exit(app.exec_())
