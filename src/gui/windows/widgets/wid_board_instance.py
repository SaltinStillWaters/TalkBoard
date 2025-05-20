from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import QWidget, QFrame, QLabel, QVBoxLayout, QHBoxLayout, QSizePolicy, QMenu, QAction, QInputDialog, QMessageBox
from gui.styles import add_frameShadow
from res import get_pixmap, get_font
from logic import move_json_file, change_board_name, delete_json_file
from .wid_qwidget_clickable import ClickableWidget
from .wid_hover_button import HoverButton
from .wid_dialog_input import CustomInputDialog
from .wid_dialog_message import CustomMessageDialog

class BoardInstance(ClickableWidget):
    board_modifications = pyqtSignal()
    board_selected = pyqtSignal(object)
    board_about_to_close = pyqtSignal()


    def __init__(self, window_manager, section, json_file):
        super().__init__()

        self.window_manager = window_manager
        self.section = section
        self.json_file = json_file

        self.setMinimumSize(300, 300)
        self.setMaximumWidth(400)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        self.setObjectName("wid_board_instance")
        self.setProperty("widget_class", "wid_board_instance")
        self.setGraphicsEffect(add_frameShadow(0, 5, 0, 0, 113, 45, 50))
        self.setCursor(Qt.PointingHandCursor)
        self.setAttribute(Qt.WA_StyledBackground, True)

        self.create_board_instance()

        if self.section == 'Dashboard':
            self.doubleClicked.connect(lambda: self.open_board())

        self.setProperty("board_state", "default")
        self.style().unpolish(self)
        self.style().polish(self)

        
    def create_board_instance(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)

        # Board Image Frame
        lyt_board_image = QHBoxLayout()
        lyt_board_image.setObjectName("lyt_board_image")

        img_board = QLabel()
        img_board.setObjectName("img_board")
        img_board.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        img_board.setFixedHeight(155)
        img_board.setPixmap(get_pixmap("reg_board.png").scaled(50, 50, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        img_board.setAlignment(Qt.AlignCenter)

        lyt_board_image.addWidget(img_board)
        layout.addLayout(lyt_board_image)

        # Board Details Frame
        frm_board_deets = QFrame()
        frm_board_deets.setObjectName("frm_board_deets")
        frm_board_deets.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        lyt_board_deets = QVBoxLayout(frm_board_deets)
        lyt_board_deets.setContentsMargins(5, 5, 5, 5)
        lyt_board_deets.setSpacing(10)

        # Board Title
        frm_board_title = QFrame()
        frm_board_title.setObjectName("frm_board_title")
        frm_board_title.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)

        lyt_board_title = QHBoxLayout(frm_board_title)
        lyt_board_title.setContentsMargins(0, 0, 0, 0)
        lyt_board_title.setSpacing(10)

        lbl_board_title = QLabel()
        lbl_board_title.setObjectName("lbl_board_title")
        lbl_board_title.setText(self.json_file['filename'])
        lbl_board_title.setFont(get_font(bold=True, italic=True))
        lbl_board_title.setWordWrap(True)
        lbl_board_title.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        lbl_board_title.adjustSize()

        btn_board_instance_settings = HoverButton("btn_board_instance_settings", "more.png", 15)
        btn_board_instance_settings.setFixedSize(30, 30)
        btn_board_instance_settings.setCursor(Qt.PointingHandCursor)

        menu = QMenu(btn_board_instance_settings)

        if self.section == 'Dashboard':
            action_open = QAction("Open", btn_board_instance_settings)
            action_edit = QAction("Rename", btn_board_instance_settings)
            action_delete = QAction("Move to Trashbin", btn_board_instance_settings)

            action_open.triggered.connect(lambda: self.open_board())
            action_edit.triggered.connect(lambda: self.change_board_name())
            action_delete.triggered.connect(lambda: self.confirm_move_board('saved_files', 'deleted_files'))
            
            menu.addAction(action_open)
            menu.addAction(action_edit)
            menu.addAction(action_delete)
        elif self.section == 'Trashbin':
            action_restore = QAction("Restore", btn_board_instance_settings)
            action_delete = QAction("Delete Permanently", btn_board_instance_settings)
            action_restore.triggered.connect(lambda: self.confirm_move_board('deleted_files', 'saved_files'))
            action_delete.triggered.connect(lambda: self.delete_board())
            menu.addAction(action_restore)
            menu.addAction(action_delete)

        btn_board_instance_settings.setMenu(menu)

        lyt_board_title.addWidget(lbl_board_title)
        lyt_board_title.addWidget(btn_board_instance_settings)
        frm_board_title.setLayout(lyt_board_title)

        # Board Dates
        frm_board_dates = QFrame()
        frm_board_dates.setObjectName("frm_board_dates")
        frm_board_dates.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        lyt_board_dates = QVBoxLayout(frm_board_dates)
        lyt_board_dates.setContentsMargins(0, 0, 0, 0)
        lyt_board_dates.setSpacing(5)

        lbl_date_created = QLabel()
        lbl_date_created.setObjectName("lbl_date_created")
        lbl_date_modified = QLabel()
        lbl_date_modified.setObjectName("lbl_date_modified")

        lbl_date_created.setText(f"<b>DATE CREATED\t:\t</b> {self.json_file['date_created']}")
        lbl_date_modified.setText(f"<b>LAST MODIFIED\t:\t</b> {self.json_file['date_created']}")

        lyt_board_dates.addWidget(lbl_date_created)
        lyt_board_dates.addWidget(lbl_date_modified)

        lyt_board_deets.addWidget(frm_board_title)
        lyt_board_deets.addWidget(frm_board_dates)

        layout.addWidget(frm_board_deets)

        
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
            message = 'restore the board?'
        else:
            section_dest = 'Board has been successfully moved to Trashbin'
            message = 'move the board to Trashbin?'

        reply = CustomMessageDialog.question(self, 'Move Board',
                                    f"Are you sure you want to {message}")

        if reply:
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
            "Are you sure you want to permanently delete this board?"
        )

        if reply:
            try:
                delete_json_file("deleted_files", self.json_file['filename'])
                self.board_modifications.emit()
            except Exception as e:
                CustomMessageDialog.critical(self, "Error", f"Failed to delete board:\n{str(e)}")

    def closeEvent(self, event):
        self.board_about_to_close.emit()
        super().closeEvent(event)