import time
import json
import threading
import queue
import re
from enum import Enum

import sounddevice as sd
from PyQt5.QtCore import QObject, pyqtSignal

from .initialize import *
from initializer import ASR_REC, ASR_QUEUE
from .utils.word_to_eq import result_catcher

class ASRSignalBridge(QObject):
    result_ready = pyqtSignal(object, object)
    
# Only allows asr_caller() to be exported outside this module
__all__ = ['asr_caller']

_rec, _q = ASR_REC, ASR_QUEUE

class Voice_Mode(Enum):
    ALWAYS_ON = 0
    CLICK_TO_SPEAK = 1
    HOLD = 2
    

# NOTE: DOESN'T NEED TO BE PASSED A BOARD_FILE ANYMORE.
#       OUTPUT OF ASR_CALLER() IS ALREADY DIRECTLY PASSED TO LINKER.LINK()
#       ...MEANING, NO NEED FOR ON_RESULT() CALLBACK
class ASR:
    _instance = None
    _board = None
    signal_bridge = ASRSignalBridge()
    
    @classmethod
    def switch_board(cls, board=None):
        print(f'From ASR:switch_board()...')
        print(f'\t...Switched Board from {cls._board} to {board}')
        cls._board = board
        cls._instance.stop_mic()

        if cls._instance.get_mode() == Voice_Mode.ALWAYS_ON:
            cls._instance.asr_caller()
        
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ASR, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        print(f'From ASR:init()...')
        if self._initialized:
            print(f'\t...already initialized')
            return
        
        print(f'\t...initializing')
        self._initialized = True

        self._mic_thread = None
        self._voice_mode = Voice_Mode.CLICK_TO_SPEAK
        self._stop_event = threading.Event()
    
    def _callback(self, indata, frames, time, status):
        if status:
            print(f'Audio status: {status}')
        _q.put(bytes(indata))


    def asr_caller(self, is_from_button=False):
        print(f'From ASR:asr_caller()...')

        if is_from_button and self._voice_mode == Voice_Mode.ALWAYS_ON:
            print('\t...early return and mic is pressed when mode is always on')
            return
        
        print(f'\t...mode is: {self._voice_mode}')

        self.stop_mic()
        self._stop_event.clear()

        match self._voice_mode:
            case Voice_Mode.ALWAYS_ON:
                if self._mic_thread is None or not self._mic_thread.is_alive():
                    print('\t\t...started always thread')
                    self._mic_thread = threading.Thread(
                                                target=self._get_voice_unli,
                                                daemon=True
                                            )
                    self._mic_thread.start()
                
            case Voice_Mode.CLICK_TO_SPEAK:
                print('\t\t...started click thread')
                self._mic_thread = threading.Thread(
                                            target=self._get_voice,
                                            daemon=True
                                        )
                self._mic_thread.start()
                
    def reset_asr_state(self):
        _rec.Reset()
        while not _q.empty():
            try:
                _q.get_nowait()
            except queue.Empty:
                break
        
    def switch_mode(self, new_mode: Voice_Mode):
        print(f'From ASR:switch_mode()...')
        print(f'\t...mode switched from {self._voice_mode} to {new_mode}')

        if self._voice_mode == new_mode:
            return
        
        self.stop_mic()            
        self._voice_mode = new_mode
            
    def stop_mic(self):
        print('<stopped mic thread>')
        self.reset_asr_state()
        if self._mic_thread and self._mic_thread.is_alive():
            self._stop_event.set()
            if threading.current_thread() != self._mic_thread:
                self._mic_thread.join()
            self._mic_thread = None
            
    # Always on
    def _get_voice_unli(self):
        print(f'From ASR:get_voice_unli()...')
        print(f'\t...started')
        if ASR._board == None:
            print('\t...board none. Returning')
            return
        
        primal_start = time.time()
        with sd.RawInputStream(samplerate=16000, blocksize=16000, dtype='int16', channels=1, callback=self._callback):
            while self._voice_mode == Voice_Mode.ALWAYS_ON:
                if (
                    ASR._board == None or
                    self._stop_event.is_set()
                ):
                    return
                
                data = _q.get()
                
                if _rec.AcceptWaveform(data):
                    res = _rec.Result()
                    res = json.loads(res).get('text', '')
                    res = re.sub(r'\[unk\]', '', res)
                    res = re.sub(r'\s+', ' ', res)
                    res = res.removeprefix('the').strip()
                    
                    if res and not res == '[unk]' and not res == 'the':
                        a = time.time()
                        self.reset_asr_state()
                        print('reset time:', time.time() - a)
                        
                        a = time.time()
                        processed = result_catcher(res)
                        print('minor processing time:', time.time() - a)

                        print('\n\n>', processed)
                        print(f'whole processing time:', time.time() - primal_start)
                        ASR.signal_bridge.result_ready.emit(ASR._board, processed)
                        primal_start = time.time()
            self.stop_mic()

                        
    # Click to Speak
    def _get_voice(self):
        print(f'From ASR:get_voice()...')
        print('\t...started')
        
        start_time = time.time()
        timeout = 5
        with sd.RawInputStream(samplerate=16000, blocksize=16000, dtype='int16', channels=1, callback=self._callback):
            while True:
                if (
                    ASR._board == None or
                    self._stop_event.is_set()
                ):
                    return
                
                try:
                    data = _q.get(timeout=2)
                except queue.Empty:
                    continue
                
                partial = _rec.PartialResult()
                if partial:
                    res = json.loads(partial).get('partial', '').strip()
                    if res and not res == 'the' and not res == '[unk]':
                        start_time = time.time()

                if _rec.AcceptWaveform(data):
                    res = _rec.Result()
                    res = json.loads(res).get('text', '').strip()
                    print(f'\n\n> {res}')
                    _rec.Reset()
                    
                    if res and not res == "[unk]":
                        processed = result_catcher(res)
                        ASR.signal_bridge.result_ready.emit(ASR._board, processed)
                        break
                
                if time.time() - start_time >= timeout:
                    print('\t...no speech, returning early')
                    break
                
            self.stop_mic()

    
    def get_mode(self):
        return self._voice_mode