def create_new_board(self):
    # When the "+" button is clicked in the dashboard window...
    # Creates a new board window and add them to the stack window.
    board_window = UI_BoardWindow(self, "untitled.json")  # Pass the manager for navigation
    self.stack_widget.addWidget(board_window)
    self.stack_widget.setCurrentWidget(board_window)

def show_dashboard(self):
    # Switching the current window to Dashboard.
    print("Switching to Dashboard Bin")
    self.stack_widget.setCurrentWidget(self.dashboard_window)  # Switch back to Dashboard

def show_trashbin(self):
    # Switching the current window to Trash Bin.
    print("Switching to Trash Bin")
    self.stack_widget.setCurrentWidget(self.trash_window)

def on_board_click(self, event):
    if event.button() == Qt.LeftButton:  # Check if the left mouse button was clicked
        self.create_new_board()