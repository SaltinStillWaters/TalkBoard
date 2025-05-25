import time

from threading import Thread, Lock, Event
from PyQt5.QtCore import Qt, QTimer, QThread, pyqtSignal, QObject
from PyQt5.QtWidgets import QWidget, QFrame, QLabel, QProgressBar, QVBoxLayout, QHBoxLayout
from PyQt5.QtGui import QPainter
from gui.styles import load_stylesheet
from res import get_pixmap

class Progress:
    def __init__(self, progress_callback, message_callback, finished_callback):
        self._progress_callback = progress_callback
        self._message_callback = message_callback
        self._finished_callback = finished_callback
        
        self._progress = 0
        self._main_message = ''
        self._sub_message = ''
        
        self._target_progress = 0
        self._lock = Lock()
        self._thread_event = Event()
        self._increment_thread = None
    
    #recheck if needed to lock this
    def update_message(self, main='', sub=''):
        main_msg = main if main else self._main_message 
        sub_msg = sub if sub else self._sub_message 

        msg = f'{main_msg}. {sub_msg}'
        self._message_callback(msg)
        
        self._main_message = main_msg
        self._sub_message = sub_msg
        
    def _increment_prog(self, inc, delay):
        while not self._thread_event.is_set():
            with self._lock:
                if self._progress < self._target_progress:
                    new_progress = min(self._progress + inc, self._target_progress)
                    self._progress = new_progress
                    self._progress_callback(new_progress)
                    
                if self._progress >= self._target_progress:
                    break

            time.sleep(delay)
                
    def update_progress(self, target, inc=1, delay=.1):
        with self._lock:
            if self._increment_thread and self._increment_thread.is_alive():
                self._thread_event.set()
                self._increment_thread.join()
                
                self._progress = self._target_progress
                self._progress_callback(self._progress)
                
            self._target_progress = target
            self._thread_event.clear()
            
            self._increment_thread = Thread(target=self._increment_prog, args=(inc, delay), daemon=True)
            self._increment_thread.start()
    
    def update_finished(self):
        with self._lock:
            self._target_progress = 100
            self._progress = 100
            self._progress_callback(100)
            self._finished_callback()
            self.stop()
    
    def stop(self):
        self._thread_event.set()
        if self._increment_thread and self._increment_thread.is_alive():
            self._increment_thread.join() 
            
class InitWorker(QObject):
    progress = pyqtSignal(int)
    message = pyqtSignal(str)
    finished = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.progress_manager = Progress(
            progress_callback=self.emit_progress, 
            message_callback=self.emit_msg,
            finished_callback=self.emit_finish,
        )
        
    def run(self):
        self.progress_manager.update_message('Initializing core libraries...')
        self.progress_manager.update_progress(10, delay=2)
        
        from initializer import global_initialize
        global_initialize(self.progress_manager)
        
        self.progress_manager.update_message('Unpacking modules...')
        self.progress_manager.update_progress(100, delay=.5)      
        self.progress_manager.update_finished()
    
    def emit_progress(self, prog):
        self.progress.emit(prog)
        
    def emit_msg(self, msg=''):
        self.message.emit(msg)
    
    def emit_finish(self):
        self.finished.emit()
        
class UI_SplashScreen(QWidget):
    def __init__(self):
        super().__init__()

        # Initializa the attributes of the splash screen
        self.setObjectName("win_splash_screen")
        self.setWindowFlag(Qt.FramelessWindowHint)
        self.setFixedSize(600, 400)

        # Loads the styles
        splash_stylesheet = load_stylesheet("splash_screen.qss")
        self.setStyleSheet(splash_stylesheet) 

        # Setups the splash screen
        self.setup_ui()

        print("Opening Talkboard...")
        self.start_backend_init()

    def paintEvent(self, event):
        painter = QPainter(self)
        # Draw the background scaled to the size of the widget
        painter.drawPixmap(self.rect(), get_pixmap("splash_bg.png"))

    def setup_ui(self):
        # Main layout for the splash screen
        lyt_main = QVBoxLayout(self)
        lyt_main.setContentsMargins(60, 250, 60, 0)  # Positioning inside main window

        # For the elements inside the splash screen
        self.frm_splash = QFrame()
        self.frm_splash.setObjectName("frm_splash")
        self.frm_splash.setFixedSize(480, 80)

        lyt_splash = QVBoxLayout()
        lyt_splash.setContentsMargins(0, 0, 0, 0)
        lyt_splash.setObjectName("lyt_splash")

        # For the Loading... and the loading percentage.
        frm_status = QFrame()
        frm_status.setObjectName("frm_status")

        lyt_status = QHBoxLayout()
        lyt_status.setContentsMargins(0, 0, 0, 0)
        lyt_status.setObjectName("lyt_status")

        self.lbl_splash_status = QLabel("LOADING...")
        self.lbl_splash_status.setObjectName("lbl_splash_status")

        self.lbl_splash_percent = QLabel()
        self.lbl_splash_percent.setObjectName("lbl_splash_percent")

        self.bar_splash_progress = QProgressBar()
        self.bar_splash_progress.setFormat("")
        self.bar_splash_progress.setObjectName("bar_splash_progress")
        self.bar_splash_progress.setValue(0)
        self.lbl_splash_percent.setText("0%")
        
        self.lbl_splash_items = QLabel("Initializing core libraries...")
        self.lbl_splash_items.setObjectName("lbl_splash_items")

        # Adding Widgets to the layout
        lyt_status.addWidget(self.lbl_splash_status)
        lyt_status.addWidget(self.lbl_splash_percent)
        frm_status.setLayout(lyt_status)

        lyt_splash.addWidget(frm_status)
        lyt_splash.addWidget(self.bar_splash_progress)
        lyt_splash.addWidget(self.lbl_splash_items)
        self.frm_splash.setLayout(lyt_splash)

        # Add the splash frame to the main layout
        lyt_main.addWidget(self.frm_splash)

    def update_progress(self, percent: int):
        self.bar_splash_progress.setValue(percent)
        self.lbl_splash_percent.setText(f"{percent} %")
    
    def update_message(self, message=''):
        self.lbl_splash_items.setText(message)

    def start_backend_init(self):
        self.thread = QThread()
        self.worker = InitWorker()
        self.worker.moveToThread(self.thread)

        self.thread.started.connect(self.worker.run)
        self.worker.progress.connect(self.update_progress)
        self.worker.message.connect(self.update_message)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        
        self.worker.finished.connect(lambda: QTimer.singleShot(500, self.open_main_window))

        self.thread.start()

    def open_main_window(self):        
        from .win_main_window import UI_WindowManager
        from asr.caller import ASR
        import linker.link as link
        
        self.close()
        main_section = UI_WindowManager()
        main_section.show()
        
        # INITIALIZES CONNECTION OF ASR TO LINKER
        ASR.signal_bridge.result_ready.connect(
            lambda board, processed: link.linker(board, processed['sentence'], processed['entities'])
        )