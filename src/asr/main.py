import sounddevice as sd
import queue
import json

from vosk import KaldiRecognizer, Model
from pathlib import Path
from utils.text_utils import *
from .initialize import *

rec, q = init_VOSK(grammar_filename='vosk_grammar.txt')

def callback(indata, frames, time, status):
    if status:
        print(f'Audio status: {status}')
    q.put(bytes(indata))

def get_voice_unli():
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=callback):
        is_start = False
        print('Say start to begin:')
        while True:
            data = q.get()
            if not is_start:
                is_start = listen_for_start(data)
                if is_start:
                    # apparently this is needed for the 'start' audio to not be carried over 
                    continue
            elif rec.AcceptWaveform(data):
                res = rec.Result()
                res = json.loads(res).get('text', '').strip()
                print(f'>: {res}')
                rec.Reset()
                
                if res or not res == "[unk]":
                    is_start = False

def listen_for_start(data):
    if not rec.AcceptWaveform(data):
        try:
            res = rec.PartialResult()
            res = json.loads(res).get('partial', '').strip()

            if res:
                print(f'waiting to start...{res}')
            if 'start' in res:
                print('started!')
                return True

        except json.JSONDecodeError:
            pass
        finally:
            rec.Reset()
    return False
                
get_voice_unli()