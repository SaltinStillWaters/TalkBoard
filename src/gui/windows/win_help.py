from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton, QTextEdit, QApplication
from PyQt5.QtCore import Qt

class HelpWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Help Center")
        self.setMinimumSize(500, 350)
        self.setWindowFlags(
            Qt.Window |
            Qt.WindowTitleHint |
            Qt.WindowMinimizeButtonHint |
            Qt.WindowCloseButtonHint
        )

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        title = QLabel("Help Center")
        title.setStyleSheet("""
            font-size: 20pt;
            font-weight: bold;
            padding: 10px;
            background-color: #13714c;
            color: white;
            border-radius: 5px;
        """)
        layout.addWidget(title)

        help_text = QTextEdit()
        help_text.setStyleSheet("""
            font-size: 9pt;
            padding-left: 15px;
        """)
        help_text.setReadOnly(True)
        help_text.setHtml("""
            TalkBoard is a virtual whiteboard that allows people to visualize speech-to-text mathematical input and performs operations. Currently, TalkBoard covers derivatives and indefinite integrals. TalkBoard supports the following operations:<br>
            <br>
            <b>Basic Operations:</b>
            <ul>
                <li>Declaration of Equations/Expressions</li>
                <li>Addition</li>
                <li>Subtraction</li>
                <li>Multiplication</li>
                <li>Division</li>
                <li>Exponents</li>
                <li>Squares, Cubes</li>
                <li>Squareroots, Cuberoots</li>
                <li>Simplification (Defaulted to right hand side in Equations)</li>
                <li>Transposition (Can transpose a term or all terms to a side)</li>
                <li>Distribution (Expansion)</li>
                <li>Graphing of Equations (only RHS) and Expressions [Limited Functionality]</li>
            </ul><br>
            <b>Derivatives:</b>
            <ul>
                <li>Only one instance of a rule can be applied at a time; other rules needed may be applied implicitly.</li>
                <li>Product Rule</li>
                <li>Quotient Rule</li>
                <li>Power Rule</li>
                <li>Chain Rule</li>
                <li>Exponential Rule</li>
            </ul><br>
            <b>Integrals:</b>
            <ul>
                <li>Steps are given by the system</li>
                <li>To proceed with the next step, keyword is "proceed"</li>
                <li>Displaying all the steps is also possible by "display all"</li>
                <li>Currently supported steps:
                    <ul>
                        <li>U-Sub</li>
                        <li>Integration by Parts</li>
                        <li>Exponential Rule</li>
                        <li>Constant Rule</li>
                        <li>Reciprocal Rule</li>
                        <li>Power Rule</li>
                        <li>Trigonometric Rules</li>
                        <li>Rewrite Rule</li>
                        <li>Constant Times Rule</li>
                        <li>Add Rule</li>
                    </ul>
                </li>
            </ul><br>
            To have a more smoother experience, using your phone as your mic or an actual dedicated mic can be useful.<br>
            <br>
            <b>TIPS:</b>
            <ul>
                <li>Make your prompts more declarative like:
                    <blockquote>Let’s add 2x + 1 to the equation.</blockquote>
                </li>
                <li>Avoid long prompts like:
                    <blockquote>Let’s see if we can find the find the sum of the equation of this and 2x + 1.</blockquote>
                </li>
                <li>If the equation is already declared, avoid trying to mention the whole equation again when prompting; instead use “this” or don’t include it to your prompt at all.
                </li>
                <li>You can click on the first instance of your equation to edit it using the keyboard.</li>
            </ul>
        """)
        layout.addWidget(help_text)
    
    def closeEvent(self, a0):
        self.parent().remove_help_window()
        return super().closeEvent(a0)