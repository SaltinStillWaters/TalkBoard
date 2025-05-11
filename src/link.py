# import initializer
from initializer import NLP_PIPELINE
from utils.text_utils import *
from spacy import displacy
# from asr.caller import asr_caller

# Packs ents from doc.ents into a dict
def pack_ents(raw_ents: tuple):
    temp_dict = {}
    for ent in raw_ents:
        if ent.label_ not in temp_dict:
            temp_dict[ent.label_] = []
        temp_dict[ent.label_].append(ent)
    print(temp_dict)
        
    return temp_dict

# Structures the ents for the sympy command
def structure_ents(packed_ents: dict):
    if not 'command' in packed_ents:
        return None # Early return, since no command to process
    
    final_ents = {
        'command': packed_ents['command'][0],
    }
    
def linker():
    # audio = asr_caller()
    audio = 'now get the derivative of <expression> using the chain rule'
    doc = NLP_PIPELINE(audio)
    
    pack_ents(doc.ents)
    
    ### Show results of nlp pipeline
    ## Dependency Parsing
    # print("Dependency Parse:")
    # for token in doc:
    #     print(f"{token.text:<12} {token.dep_:<10} {token.head.text:<12} {token.pos_:<6}")

    # # Named Entity Recognition
    # print("\nNamed Entities:")
    # for ent in doc.ents:
    #     print(f"{ent.text:<20} {ent.label_:<10}")
    
# linker()
def test():
    texts = read_jsonl('src/sample.jsonl')
    for text in texts:
        doc = NLP_PIPELINE(text['text'])
        
        html = displacy.render(doc, style='dep')
        with open(f"output_dep_{i}.html", "w", encoding="utf-8") as f:
            f.write(html)
        # Dependency Parsing
        print("=================================================================")
        for token in doc:
            print(f"{token.text:<12} {token.dep_:<10} {token.head.text:<12} {token.pos_:<6}")
test()