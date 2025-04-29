import sounddevice as sd
from vosk import KaldiRecognizer, Model
import queue
from word2number import w2n
import json
import math
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent 
file_path = ROOT_DIR / "vosk_grammar.txt"  

# model = Model(str(ROOT_DIR / 'vosk-model-en-us-0.22-lgraph'))
model = Model(lang='en-us')

with file_path.open('r', encoding='utf-8') as f:
    grammar = f.read().strip()

    
rec = KaldiRecognizer(model, 16000, grammar)
rec.SetWords(False) #simplifies output to transcribed text only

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
        'add': '+',
        'positive': '+',
        'minus': '-',
        'subtract': '-',
        'negative': '-',
        'over': '/',
        'times': '*',
        'raised': '**',
        'raise': '**',
        'square': '** 2',
        'squared': '** 2',
        'cube': '** 3',
        'cubed': '** 3',
        'dot': '.',
        'point': '.',
    }

supported_nums = {
    "zero": True,
    "one": True,
    "two": True,
    "three": True,
    "four": True,
    "five": True,
    "six": True,
    "seven": True,
    "eight": True,
    "nine": True,
    "ten": True,
    "eleven": True,
    "twelve": True,
    "thirteen": True,
    "fourteen": True,
    "fifteen": True,
    "sixteen": True,
    "seventeen": True,
    "eighteen": True,
    "nineteen": True,
    "twenty": True,
    "thirty": True,
    "forty": True,
    "fifty": True,
    "sixty": True,
    "seventy": True,
    "eighty": True,
    "ninety": True,
    "hundred": True,
    "thousand": True,
    "million": True,
}

"""
    dict for words that precedes 'to'
    example: 'raised to'
    used a dict so it could find the words in O(1) time
"""
is_preceders = {
    'raised' : True, 
    'raise': True,
    'equal' : True,
}

def result_catcher(raw_input):
    voice_input = json.loads(raw_input)['text'].strip()
    print('input: ', voice_input)
    
    #value to return by func
    result = ''
    #last number sequence
    number_seqeunce = ''
    #if word is preceded by an entry in is_preceders
    is_preceded = False
    
    for word in voice_input.split():
        print('curr word: ', word)
        #executes if word is a number defined in supported_nums
        try:
            if word.strip() == 'two' and is_preceded:
                print('-> num seq = two and is preceded')
                continue
            #purpose is to produce a KeyError if word is not num
            supported_nums[word]
            number_seqeunce += ' ' + word
            
        #executes if word is not num
        except KeyError:
            if word == '[unk]':
                print('uknown word')
                continue
            
            #converts the number_sequence to a number
            if not number_seqeunce == '':
                try:
                    result += ' ' + str(w2n.word_to_num(number_seqeunce))
                except:
                    print('error in w2n')
                    print('number_seq: ', number_seqeunce)
            try:
                is_preceders[word]
                is_preceded = True
            except KeyError:
                is_preceded = False
            
            try:
                result += ' ' + operator_to_symbol[word]
            except KeyError:
                if not number_seqeunce == '':
                    result += ' * ' + word
                else:
                    result += ' ' + word
            
            number_seqeunce = ''
        print('result aggregate: ', result)
        print('============================')
    if not number_seqeunce == '':
        print('-> number sequence: ', number_seqeunce)
        result += ' ' + str(w2n.word_to_num(number_seqeunce))
    
    result = result.replace(' ', '')
    return result
            
            
    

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