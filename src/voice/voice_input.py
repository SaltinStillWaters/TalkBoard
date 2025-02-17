import sounddevice as sd
from vosk import KaldiRecognizer, Model
import queue
from word2number import w2n
import json
import math
from pathlib import Path

model = Model(lang='en-us')


ROOT_DIR = Path(__file__).resolve().parent 
file_path = ROOT_DIR / "vosk_grammar.txt"  

with file_path.open('r', encoding='utf-8') as f:
    grammar = f.read().strip()

    
rec = KaldiRecognizer(model, 16000, grammar)
rec.SetWords(True)

q = queue.Queue()

def callback(indata, frames, time, status):
    if status:
        print(status)
    q.put(bytes(indata))

def get_count(num):
    num = math.fabs(num)
    return (int(math.log10(num)) + 1)

operator_to_symbol = {
        'equal': '=', 
        'equals': '=',
        'plus': '+',
        'minus': '-',
        'over': '/',
        'times': '*'
    }

def result_catcher(rec):
    result = json.loads(rec)['text'].strip()
    
    converted = ''
    aggregate = -1
    last_num = -1
    
    for x in result.split(' '):
        try: #try because word_to_num generated exception if arg is not a num
            curr = w2n.word_to_num(x)
            curr_count = get_count(curr)
            last_num_count = get_count(last_num)
            
            if last_num_count == 2 and curr_count == 1: #makes '20 1' into '21'
                aggregate += curr
            elif aggregate >= 0: 
                aggregate_count = get_count(aggregate)
                if aggregate_count == curr_count:
                    aggregate *= math.pow(10, aggregate_count)
                    aggregate += curr
                elif curr_count == 1:
                    aggregate *= 10
                    aggregate += curr
            else: #means x is the first number in a number sequence
                aggregate = curr
            
            last_num = curr
            
        except ValueError: #enters except if x is not a num
            if not aggregate == -1:
                converted += ' ' + str(aggregate)
            
            try:
                converted += ' ' + operator_to_symbol[x]
                
            except KeyError: 
                #means the last aggregate is a number and the next char sequence is a variable
                if last_num >= 0:
                    converted += ' * ' + x
                else:
                    converted += ' ' + x
                                
            aggregate = -1
            last_num = -1 #reset as last_num is not a number

    try:
        if not aggregate == -1:
            converted += ' ' + str(aggregate)
    except:
        converted += x
    
    return converted
    # print('original:', result)
    # print('new:', converted)
    # print('------------>\n')


def get_voice_input():
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=callback):
        print('Speak now:')
        while True:
            data = q.get()
            if rec.AcceptWaveform(data):
                return result_catcher(rec.Result())
            # else:
            #     pass
                # print(rec.PartialResult())