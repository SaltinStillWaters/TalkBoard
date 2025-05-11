import config
import time

# import initializer
from initializer import NLP_PIPELINE
from asr.caller import asr_caller

def filter_ents(raw_ents: tuple):
    temp_dict = {}
    for ent in raw_ents:
        if ent.label_ not in temp_dict:
            temp_dict[ent.label_] = []
        temp_dict[ent.label_].append(ent)
    print(temp_dict)
    return temp_dict

def linker(board):
    # audio = asr_caller()
    audio = 'now get the derivative of <expression> using the chain rule'
    doc = NLP_PIPELINE(audio)
    
    print(type(doc.ents))
    for ent in doc.ents:
        print(type(ent))
        for token in ent:
            print(type(token))
            break
        break
    
    ### Show results of nlp pipeline
    # # Dependency Parsing
    # print("Dependency Parse:")
    # for token in doc:
    #     print(f"{token.text:<12} {token.dep_:<10} {token.head.text:<12} {token.pos_:<6}")

    # # Named Entity Recognition
    # print("\nNamed Entities:")
    # for ent in doc.ents:
    #     print(f"{ent.text:<20} {ent.label_:<10}")