from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import QWidget, QFrame, QLabel, QVBoxLayout, QHBoxLayout, QSizePolicy, QMenu, QAction, QInputDialog, QMessageBox
from gui.styles import add_frameShadow
from res import get_pixmap, get_font
from logic import move_json_file, change_board_name, delete_json_file
from .wid_qwidget_clickable import ClickableWidget
from .wid_hover_button import HoverButton
from .wid_dialog_input import CustomInputDialog
from .wid_dialog_message import CustomMessageDialog

class BoardInstance(QWidget):
    board_modifications = pyqtSignal()

    def __init__(self, window_manager, section, json_file):
        super().__init__()

        self.window_manager = window_manager
        self.section = section
        self.json_file = json_file

        self.setMinimumSize(300, 300)
        self.setMaximumWidth(400)  # Optional limit to prevent ultra wide boards
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        self.create_board_instance()
        
    def create_board_instance(self):
        board_title = self.json_file['filename']
        wid_board_instance = ClickableWidget(self)
        wid_board_instance.setObjectName("wid_board_instance")
        wid_board_instance.setProperty("widget_class", "wid_board_instance")
        wid_board_instance.setMinimumHeight(300)  # or something appropriate
        wid_board_instance.setMinimumWidth(300)  # or something appropriate
        # Adds a shadow for depth effect
        wid_board_instance.setGraphicsEffect(add_frameShadow(500, 0, 0, 0, 113, 45, 100))
        wid_board_instance.setCursor(Qt.PointingHandCursor)  # Change cursor to indicate clickability
        wid_board_instance.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)

        lyt_board_instance = QVBoxLayout(wid_board_instance)
        lyt_board_instance.setContentsMargins(10, 10, 10, 10)  # Prevents layout overlap
        lyt_board_instance.setSpacing(5)

        # --------------------------------------------------------------------------------------
        # Board Image
        brd_image = QLabel(wid_board_instance)
        brd_image.setObjectName("brd_image")
        brd_image.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        brd_image.setFixedHeight(155)
        brd_image.setPixmap(get_pixmap("board.png").scaled(50, 50, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        brd_image.setAlignment(Qt.AlignCenter)  # Center the image
        
        # Horizontal Line Below Board IMage
        line_separator = QFrame(wid_board_instance)
        line_separator.setObjectName("hdr_line_separator")
        line_separator.setFixedHeight(2)  # Thickness of the line
        
        # --------------------------------------------------------------------------------------
        # Board Details Frame
        frm_board_deets = QFrame(wid_board_instance)
        frm_board_deets.setObjectName("frm_board_deets")
        frm_board_deets.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        lyt_board_deets = QVBoxLayout(frm_board_deets)
        lyt_board_deets.setContentsMargins(5, 5, 5, 5)
        lyt_board_deets.setSpacing(10)

        # --------------------------------------------------------------------------------------
        # Board Title Frame
        frm_board_title = QFrame(frm_board_deets)
        frm_board_title.setObjectName("frm_board_title")
        frm_board_title.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)

        lyt_board_title = QHBoxLayout(frm_board_title)
        lyt_board_title.setContentsMargins(0, 0, 0, 0)
        lyt_board_title.setSpacing(10)

        # Board Title
        lbl_board_title = QLabel(frm_board_title)
        lbl_board_title.setObjectName("lbl_board_title")
        lbl_board_title.setText(board_title)
        lbl_board_title.setFont(get_font(bold=True, italic=True))  # Italic subtitle
            # Allow QLabel to wrap text
        lbl_board_title.setWordWrap(True)  
            # Ensure it expands horizontally but wraps its height
        lbl_board_title.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)  
        lbl_board_title.adjustSize()  # Adjust to content

        # --------------------------------------------------------------------------------------
        # Board Settings Button (⋮)
        btn_board_instance_settings = HoverButton("btn_board_instance_settings", "more.png", 15)
        btn_board_instance_settings.setFixedSize(30, 30)
        btn_board_instance_settings.setCursor(Qt.PointingHandCursor)

        # Create the menu
        menu = QMenu(btn_board_instance_settings)

        if self.section == 'Dashboard':
            action_edit = QAction("Rename", btn_board_instance_settings)
            action_delete = QAction("Move to Trashbin", btn_board_instance_settings)

            # Connect actions to functions
            action_edit.triggered.connect(lambda: self.change_board_name())
            action_delete.triggered.connect(lambda: self.confirm_move_board('saved_files', 'deleted_files'))

            menu.addAction(action_edit)
            menu.addAction(action_delete)

        elif self.section == 'Trashbin':
            action_restore = QAction("Restore", btn_board_instance_settings)
            action_delete = QAction("Delete Permanently", btn_board_instance_settings)

            action_restore.triggered.connect(lambda: self.confirm_move_board('deleted_files', 'saved_files'))  # Add functionality as needed
            action_delete.triggered.connect(lambda: self.delete_board())

            menu.addAction(action_restore)
            menu.addAction(action_delete)

        # Attach the menu to the button
        btn_board_instance_settings.setMenu(menu)

        # --------------------------------------------------------------------------------------
        # Board Dates Frame
        frm_board_dates = QFrame(frm_board_deets)
        frm_board_dates.setObjectName("frm_board_dates")
        frm_board_dates.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        lyt_board_dates = QVBoxLayout(frm_board_dates)
        lyt_board_dates.setContentsMargins(0, 0, 0, 0)
        lyt_board_dates.setSpacing(5)

        lbl_date_created = QLabel(frm_board_dates)
        lbl_date_created.setObjectName("lbl_date_created")
        
        lbl_date_modified = QLabel(frm_board_dates)
        lbl_date_modified.setObjectName("lbl_date_modified")

        # Setting the text of the label
        lbl_date_created.setText(f"<b>DATE CREATED\t:\t</b> {self.json_file['date_created']}")
        lbl_date_modified.setText(f"<b>LAST MODIFIED\t:\t</b> {self.json_file['date_created']}")

        # --------------------------------------------------------------------------------------
        # Add Widgets to Layouts
        lyt_board_title.addWidget(lbl_board_title)
        lyt_board_title.addWidget(btn_board_instance_settings)
        frm_board_title.setLayout(lyt_board_title)

        lyt_board_dates.addWidget(lbl_date_created)
        lyt_board_dates.addWidget(lbl_date_modified)
        frm_board_dates.setLayout(lyt_board_dates)

        lyt_board_deets.addWidget(frm_board_title)
        lyt_board_deets.addWidget(frm_board_dates)
        frm_board_deets.setLayout(lyt_board_deets)

        lyt_board_instance.addWidget(brd_image)
        lyt_board_instance.addWidget(line_separator)
        lyt_board_instance.addWidget(frm_board_deets)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(wid_board_instance)

        wid_board_instance.clicked.connect(lambda: self.open_board())
        
    def open_board(self):
        try:
            print(f"Opening board {self.json_file['filename']}...")
            self.window_manager.open_board(self.json_file['filename'], True)
        except Exception as e:
            print(f"Error opening new board: {e}")
        
    def change_board_name(self):
        dialog = CustomInputDialog("Rename Board", "Enter new board name:", self)
        new_name, ok = dialog.getText()

        if ok and new_name:
            confirm = CustomMessageDialog.question(
                self,
                "Rename Board",
                f"Are you sure you want to rename the board to '{new_name}'?"
            )

            if confirm:
                try:
                    success = change_board_name("saved_files", self.json_file['filename'], new_name)
                    if success:
                        # Optional: you can show a styled success dialog too
                        self.board_modifications.emit()
                    else:
                        CustomMessageDialog.question(self, "Rename Failed", "Board name may already exist.")
                except Exception as e:
                    CustomMessageDialog.question(self, "Error", f"An error occurred:\n{str(e)}")

    def confirm_move_board(self, origin, destination):
        if destination == 'saved_files':
            section_dest = 'Board has been successfully restored.'
            message = 'move the board to Trashbin?'
        else:
            section_dest = 'Board has been successfully moved to Trashbin'
            message = 'restore the board?'

        reply = CustomMessageDialog.question(self, 'Move Board',
                                    f"Are you sure you want to {message}")

        if reply == CustomMessageDialog.Yes:
            try:
                move_json_file(origin, self.json_file['filename'], destination)
                print(section_dest)

                # Emit the signal here so dashboard can refresh
                self.board_modifications.emit()

            except Exception as e:
                CustomMessageDialog.critical(self, 'Error', f"Failed to move board: {str(e)}")


    # Function to delete JSON file
    def delete_board(self):
        reply = CustomMessageDialog.question(
            self,
            'Delete Board',
            "Are you sure you want to delete this board?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == CustomMessageDialog.Yes:
            try:
                delete_json_file("deleted_files", self.json_file['filename'])  # Adjust folder name as needed
                print('A Board has been successfully deleted.')
                self.board_modifications.emit()  # Notify dashboard to refresh
            except Exception as e:
                CustomMessageDialog.critical(self, 'Error', f"Failed to delete board: {str(e)}")