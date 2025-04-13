import sounddevice as sd
import queue
import json

from vosk import KaldiRecognizer, Model
from pathlib import Path
from utils.text_utils import *

def initModel(model, samplerate=16000, is_verbose=False, grammar=None):
    model_args = [model, samplerate]
    if grammar:
        model_args.append(grammar)
    
    rec = KaldiRecognizer(*model_args)    
    rec.SetWords(False) #simplifies output to transcribed text only
    q = queue.Queue()
    
    return rec, q


ASR_DIR = Path(__file__).resolve().parent
model = Model(str(ASR_DIR / 'models/en-us-0.22-lgraph'))

grammar = read_file(str(ASR_DIR / 'vosk_grammar.txt'))
rec, q = initModel(model, grammar=grammar)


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
            elif rec.AcceptWaveform(data):
                res = rec.Result()
                print(res)
                rec.Reset()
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