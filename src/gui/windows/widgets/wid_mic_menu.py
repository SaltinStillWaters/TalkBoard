import sounddevice as sd
from res import set_iconSize
from .wid_hover_button import HoverButton
from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QScrollArea, QMenu, QWidgetAction, QActionGroup, QRadioButton, QSizePolicy
from PyQt5.QtCore import Qt, QPoint
from asr.caller import Voice_Mode, ASR

from logic.json_functions import update_json_file

class MicOptionsButton(HoverButton):
    def __init__(self, asr_instance : ASR, parent=None):
        super().__init__(None, 'mic_up.png', 40, parent=parent)
        self.parent = parent
        self.asr_instance = asr_instance
        self.setIconSize(set_iconSize(20, 40))
        self.setMaximumWidth(20)
        self.setContentsMargins(0, 0, 0, 0)
        self.clicked.connect(self.show_mic_optns)
    
    def show_mic_optns(self):
        menu = QMenu()
        menu.setStyleSheet("""
            QMenu {
                background-color: #ffffff;
                border: 1px solid #ccc;
                padding: 5px 5px 5px 22px;
            }
        """)        
        
        header1 = QLabel("Mic Inputs")
        header1.setStyleSheet("margin: 4px 0px; font-weight: bold;")
        header_action1 = QWidgetAction(self)
        header_action1.setDefaultWidget(header1)
        menu.addAction(header_action1)
        
        scroll_widget_inputs = QWidget()
        scroll_layout_inputs = QVBoxLayout(scroll_widget_inputs)
        scroll_layout_inputs.setContentsMargins(0, 0, 0, 0)
        
        mic_group = QActionGroup(self.parent)
        mic_group.setExclusive(True)
        
        default_index = sd.default.device[0] if sd.default.device else None
        
        for i, device in self.get_active_input_devices():
            radio_btn = QRadioButton(device)
            if i == default_index:
                radio_btn.setChecked(True)
            radio_btn.toggled.connect(lambda checked, opt=i: self.set_default_mic(opt) if checked else None)
            scroll_layout_inputs.addWidget(radio_btn)

        scroll_layout_inputs.addStretch()
        scroll_widget_inputs.adjustSize()

        scroll_area_inputs = QScrollArea()
        scroll_area_inputs.setWidgetResizable(True)
        scroll_area_inputs.setWidget(scroll_widget_inputs)
        scroll_area_inputs.setMaximumHeight(150)
        scroll_area_inputs.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        scroll_area_inputs.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll_area_inputs.setStyleSheet("""
            QScrollArea {
                background-color: #ffffff;
                border: none;
            }
            
            QScrollArea > QWidget > QWidget {
                background-color: #ffffff;
            }
            QScrollBar:vertical {
                width: 6px;
                background: transparent;
            }
            QScrollBar::handle:vertical {
                background: #ccc;
                border-radius: 3px;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0;
            }
        """)
        
        scroll_action_inputs = QWidgetAction(self)
        scroll_action_inputs.setDefaultWidget(scroll_area_inputs)
        menu.addAction(scroll_action_inputs)
        
        menu.addSeparator()
        
        header2 = QLabel("Mic Mode")
        header2.setStyleSheet("margin: 4px 0px; font-weight: bold;")
        header_action2 = QWidgetAction(self)
        header_action2.setDefaultWidget(header2)
        menu.addAction(header_action2)
        
        scroll_widget_modes = QWidget()
        scroll_layout_modes = QVBoxLayout(scroll_widget_modes)
        scroll_layout_modes.setContentsMargins(0, 0, 0, 0)
        
        mic_mode = QActionGroup(self.parent)
        mic_mode.setExclusive(True)
        
        mic_modes = [
                        ("Always On", Voice_Mode.ALWAYS_ON),
                        ("Click to Speak", Voice_Mode.CLICK_TO_SPEAK),
                    ]
        
        current_mode = self.asr_instance.get_mode()
        print('Current mic mode:', current_mode)
        
        for option, mode in mic_modes:
            radio_btn = QRadioButton(option)
            if mode == current_mode:
                radio_btn.setChecked(True)
            radio_btn.toggled.connect(lambda checked, opt=mode: self.set_mic_mode(opt) if checked else None)
            scroll_layout_modes.addWidget(radio_btn)
            
            
        scroll_layout_modes.addStretch()
        scroll_widget_modes.adjustSize()

        scroll_area_modes = QScrollArea()
        scroll_area_modes.setWidgetResizable(True)
        scroll_area_modes.setWidget(scroll_widget_modes)
        scroll_area_modes.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        scroll_area_modes.setMaximumHeight(80)
        scroll_area_modes.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll_area_modes.setStyleSheet("""
            QScrollArea {
                background-color: #ffffff;
                border: none;
            }
            QScrollArea > QWidget > QWidget {
                background-color: #ffffff;
            }
            QScrollBar:vertical {
                width: 6px;
                background: transparent;
            }
            QScrollBar::handle:vertical {
                background: #ccc;
                border-radius: 3px;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0;
            }
        """)
        
        scroll_action_modes = QWidgetAction(self)
        scroll_action_modes.setDefaultWidget(scroll_area_modes)
        menu.addAction(scroll_action_modes)
            
        menu.adjustSize()
        btn_pos = self.parent.mapToGlobal(self.parent.rect().topRight())

        menu_height = menu.sizeHint().height()

        adjusted_pos = btn_pos - QPoint(0, menu_height)

        menu.exec_(adjusted_pos)
    
    def get_active_input_devices(self):
        devices = sd.query_devices()
        seen = set()
        active_inputs = []

        for i, device in enumerate(devices):
            if device['max_input_channels'] > 0:
                try:
                    with sd.InputStream(device=i, channels=1):
                        key = device['name'].strip().lower()
                        if key not in seen:
                            seen.add(key)
                            active_inputs.append((i, device['name']))
                except Exception:
                    pass

        return active_inputs
    
    def set_default_mic(self, index):
        current_output = sd.default.device[1] if sd.default.device else None
        print(index, current_output)
        self.asr_instance.stop_mic()
        
        sd.default.device = (index, current_output)
        if self.asr_instance.get_mode() == Voice_Mode.ALWAYS_ON:
            self.asr_instance.asr_caller()
            
        update_json_file('preferences.json', 'default_mic', index)
        
    def set_mic_mode(self, mode):
        self.asr_instance.switch_mode(mode)
        print(self.asr_instance.get_mode())
        if self.asr_instance.get_mode() == Voice_Mode.ALWAYS_ON:
            self.asr_instance.asr_caller()
        
        update_json_file('preferences.json', 'mic_mode', mode.value)