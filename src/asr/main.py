import sounddevice as sd
import json

from config import *
from utils.text_utils import *
from .initialize import *

rec, q = init_VOSK(grammar_filename='vosk_grammar.txt')

def callback(indata, frames, time, status):
    if status:
        print(f'Audio status: {status}')
    q.put(bytes(indata))

def asr_caller():
    match voice_mode:
        case Voice_Mode.ALWAYS_ON:
            get_voice_unli()
        case Voice_Mode.CLICK_TO_SPEAK:
            get_voice()

# Click to Speak
def get_voice():
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=callback):
        while True:
            data = q.get()
            if rec.AcceptWaveform(data):
                res = rec.Result()
                res = json.loads(res).get('text', '').strip()
                print(f'> {res}')
                rec.Reset()
                
                if res and not res == "[unk]":
                    break

# Always on
def get_voice_unli():
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=callback):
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