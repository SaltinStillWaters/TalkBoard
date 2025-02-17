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
        'times': '*',
        'raised': '**',
        'raise': '**',
        'square': '** 2',
        'squared': '** 2',
        'cube': '** 3',
        'cubed': '** 3',
    }

"""
    dict for words that precedes 'to'
    example: 'raised to'
    used a dict so it could find the words in O(1) time
"""
to_preceders = {
    'raised' : True, 
    'raise': True,
    'equal' : True,
}

def result_catcher(rec):
    result = json.loads(rec)['text'].strip()
    
    #holds the result of the function
    converted = ''
    
    #aggregate for consecutive numbers (since 241 is actually 'two hundred-forty-one')
    aggregate = -1 
    
    last_num = -1
    last_word = ''
    
    for x in result.split(' '):
        try: #try because word_to_num generated exception if x is not a num
            curr = w2n.word_to_num(x)
            curr_count = get_count(curr)
            last_num_count = get_count(last_num)
            
            #makes '20 1' into '21'
            if last_num_count == 2 and curr_count == 1: 
                aggregate += curr
            
            #means the last word is a number
            elif aggregate >= 0: 
                aggregate_count = get_count(aggregate)
                
                #example: 'twenty-twenty' becomes 2020
                if aggregate_count == curr_count:
                    aggregate *= math.pow(10, aggregate_count)
                    aggregate += curr
                
                #example: 'one-two' becomes 12
                elif curr_count == 1:
                    aggregate *= 10
                    aggregate += curr
                
                #im thinking of making this throw an exception
                #possible conditions: 'twenty-three-hundred'
                else:
                    pass
                
            #means x is the first number in a number sequence
            else: 
                try:
                    print('trying raised')
                    to_preceders[last_word]
                    print('passed')
                    if curr == 2:
                        print('curr is 2')
                        last_num = -1
                        last_word = ''
                        aggregate = -1
                        continue
                    
                except KeyError:
                    print('not raised')
                    print('last word: ', last_word)
                    aggregate = curr
            
            last_num = curr
            last_word = ''
            
        #enters except if x is not a num
        except ValueError: 
            if x == '[unk]':
                print('UNK')
                # continue
            
            #means last input sequence is a number, so convert add it to converted as is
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
            
            last_word = x          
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