import sounddevice as sd
import json
import threading
from enum import Enum
from .initialize import *
from initializer import ASR_REC, ASR_QUEUE
from .utils.word_to_eq import result_catcher
from PyQt5.QtCore import QObject, pyqtSignal

class ASRSignalBridge(QObject):
    result_ready = pyqtSignal(object, object)
    
# Only allows asr_caller() to be exported outside this module
__all__ = ['asr_caller']

rec, q = ASR_REC, ASR_QUEUE

class Voice_Mode(Enum):
    ALWAYS_ON = 0
    CLICK_TO_SPEAK = 1
    HOLD = 2
    
# Instantiate an ASR obj first, then call asr_caller if you need to get input.
# To switch, simply use switch mode. Config.py will no longer be used
# If ALWAY_ON is the mode, then you need to supply a callback to asr_caller()
#   the output will be sent to that callback

class ASR:
    _instance = None
    _board = None
    signal_bridge = ASRSignalBridge()
    
    @classmethod
    def switch_board(cls, board=None):
        print('switched board to ')
        cls.board = board
        if cls._instance.get_mode() == Voice_Mode.ALWAYS_ON:
            cls._instance.stop_always_on()
            if board:
                cls._instance.asr_caller()
        
    def __new__(cls, board=None):
        if cls._instance is None:
            cls._instance = super(ASR, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self, board=None):
        if self._initialized:
            return
        self._initialized = True

        self._always_on_thread = None
        self._voice_mode = Voice_Mode.CLICK_TO_SPEAK
        self._stop_event = threading.Event()
        # self.board = board
    
    def _callback(self, indata, frames, time, status):
        if status:
            print(f'Audio status: {status}')
        q.put(bytes(indata))


    def asr_caller(self, on_result=None):
        print(self._voice_mode)
        match self._voice_mode:
            case Voice_Mode.ALWAYS_ON:
                if self._always_on_thread is None or not self._always_on_thread.is_alive():
                    print('started mic thread')
                    self._stop_event.clear()
                    self._always_on_thread = threading.Thread(
                                                target=self._get_voice_unli,
                                                args=(on_result,),
                                                daemon=True
                                            )
                    self._always_on_thread.start()
                
            case Voice_Mode.CLICK_TO_SPEAK:
                return self._get_voice(on_result)
    
    def switch_mode(self, new_mode: Voice_Mode):
        if self._voice_mode == new_mode:
            return
        
        if new_mode == Voice_Mode.CLICK_TO_SPEAK:
            self.stop_always_on()
            
        self._voice_mode = new_mode
            
    def stop_always_on(self):
        print('stopped mic thread')
        if self._always_on_thread and self._always_on_thread.is_alive():
            self._stop_event.set()
            if threading.current_thread() != self._always_on_thread:
                self._always_on_thread.join()
            self._always_on_thread = None
            
    # Always on
    def _get_voice_unli(self, on_result):
        print('started voice unli')
        if ASR.board == None:
            print('board none. Returning')
            return
        
        with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=self._callback):
            while self._voice_mode == Voice_Mode.ALWAYS_ON:
                if ASR.board == None:
                    print('board is non inside while->.')
                    self.stop_always_on()
                    
                if self._stop_event.is_set():
                    print(' >Returning...')
                    return
                
                data = q.get()
                if rec.AcceptWaveform(data):
                    res = rec.Result()
                    res = json.loads(res).get('text', '').strip()
                    # print(f'> {res}')
                    rec.Reset()
                    
                    if res and not res == "[unk]":
                        processed = result_catcher(res)
                        print('\n\n', processed)
                        ASR.signal_bridge.result_ready.emit(ASR.board, processed)
                        # on_result(ASR.board, processed)

                        
    # Click to Speak
    def _get_voice(self, on_result):
        print('??did run')
        with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=self._callback):
            while True:
                data = q.get()
                if rec.AcceptWaveform(data):
                    res = rec.Result()
                    res = json.loads(res).get('text', '').strip()
                    print(f'\n\n> {res}')
                    rec.Reset()
                    
                    if res and not res == "[unk]":
                        processed = result_catcher(res)
                        on_result(ASR.board, processed)
                        print('??did run')
                        break

    
    def get_mode(self):
        return self._voice_mode