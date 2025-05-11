import sounddevice as sd
import json

from config import *
from utils.text_utils import *
from initializer import ASR_REC, ASR_QUEUE

# Only allows asr_caller() to be exported outside this module
__all__ = ['asr_caller']

rec, q = ASR_REC, ASR_QUEUE

def asr_caller():
    """
        Call this every time the voice input method is changed,
        or if the Click-to-Speak button was press.
    """
    match voice_mode:
        case Voice_Mode.ALWAYS_ON:
            return _get_voice_unli()
        case Voice_Mode.CLICK_TO_SPEAK:
            return _get_voice()
        case Voice_Mode.HOLD:
            return _get_voice_hold()
            
def _callback(indata, frames, time, status):
    if status:
        print(f'Audio status: {status}')
    q.put(bytes(indata))

# Click to Speak
def _get_voice():
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=_callback):
        while True:
            data = q.get()
            if rec.AcceptWaveform(data):
                res = rec.Result()
                res = json.loads(res).get('text', '').strip()
                print(f'> {res}')
                rec.Reset()
                
                if res and not res == "[unk]":
                    break
        return res

# Hold
def _get_voice_hold(end_listener=None):
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=_callback):
        while True:
            if end_listener and not end_listener():
                break
            
            data = q.get()
            rec.AcceptWaveform(data)
            
        res = json.loads(rec.FinalResult()).get("text", "").strip()
        print(f"> {res}")
        rec.Reset()
        return res
                
# Always on
def _get_voice_unli():
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=_callback):
        is_start = False
        print('Say start to begin:')
        while True and voice_mode == Voice_Mode.ALWAYS_ON:
            data = q.get()
            if not is_start:
                is_start = listen_for_start(data)
                if is_start:
                    # apparently this is needed for the 'start' audio to not be carried over 
                    continue
            elif rec.AcceptWaveform(data):
                res = rec.Result()
                res = json.loads(res).get('text', '').strip()
                print(f'> {res}')
                rec.Reset()
                
                if res and not res == "[unk]":
                    is_start = False
                    #add way to return val here

def listen_for_start(data):
    if not rec.AcceptWaveform(data):
        try:
            print(f'waiting to start...')
            
            res = rec.PartialResult()
            res = json.loads(res).get('partial', '').strip()
            
            if 'start' in res:
                print('started!')
                return True

        except json.JSONDecodeError:
            pass
        finally:
            rec.Reset()
    return False