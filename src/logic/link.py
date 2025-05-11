import config
import time

# import initializer
from initializer import NLP_PIPELINE
from asr.caller import asr_caller

def linker(board):
    # audio = asr_caller()
    audio = 'now get the derivative of <expression> using the chain rule'
    doc = NLP_PIPELINE(audio)
    
    
    ### Show results of nlp pipeline
    # # Dependency Parsing
    # print("Dependency Parse:")
    # for token in doc:
    #     print(f"{token.text:<12} {token.dep_:<10} {token.head.text:<12} {token.pos_:<6}")

    # # Named Entity Recognition
    # print("\nNamed Entities:")
    # for ent in doc.ents:
    #     print(f"{ent.text:<20} {ent.label_:<10}")