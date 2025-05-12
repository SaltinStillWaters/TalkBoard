import re
# import initializer

from initializer import NLP_PIPELINE
from utils.text_utils import *
from spacy import displacy
# from asr.caller import asr_caller

cmd2category = {
    'define': re.compile(r'\b(say|have|define|write|set)\b|(?<!lets\s)(?<!let us\s)\blet\b'),
    'graph': re.compile(r'\b(graph|draw|plot|illustrate)\b'),
}

cmd2op = {
    'add': re.compile(r'\b(add|sum|plus)\b'),
    'sub': re.compile(r'\b(subtract|minus|difference)\b'),
    'mult': re.compile(r'\b(times|multiply)\b'),
    'div': re.compile(r'\b(divide|over)\b'),
    'raise_to': re.compile(r'\braise\b'),
    'square': re.compile(r'\bsquare\b'),
    'cube': re.compile(r'\bcube\b'),
    'square_root': re.compile(r'\bsquare +root\b'),
    'cube_root': re.compile(r'\bcube +root\b'),
    'transpose': re.compile(r'\btranspose\b'),
    'product_rule': re.compile(r'\bproduct +rule\b'),
    'quotient_rule': re.compile(r'\bquotient +rule\b'),
    'power_rule': re.compile(r'\bpower +rule\b'),
    'exponential_rule': re.compile(r'\b(exponential|exponent) +rule\b'),
    'chain_rule': re.compile(r'\bchain +rule\b'),
    'simplify_no_method': re.compile(r'\bsimplify\b'),
    'derivative_no_method': re.compile(r'\b(deriv|differenti)'),
    'integrate_no_method': re.compile(r'\b(integra)'),
}
# things to add: define if integral or derivative, transpose terms vs all, no method, simplify w/o method

# Structures the ents for the sympy command
def structure_ents(packed_ents: dict):
    structured_dict = {}
    # get direct command
    re_dict = cmd2category | cmd2op
    for command in packed_ents['command']:
        for cmd_type, pattern in re_dict.items():
            if pattern.search(command.text):
                structured_dict['command'] = cmd_type
                if not 'no_method' in cmd_type: #allow no_method to be overwritten
                    break
            
    if not 'command' in structured_dict:
        for method in packed_ents['method']:
            for cmd_type, pattern in re_dict.items():
                if pattern.search(method.text):
                    structured_dict['command'] = cmd_type
                    if not 'no_method' in cmd_type:
                        break
    
    if not 'command' in structured_dict:
        return None #no command to process

    return structured_dict
        
# Packs ents from doc.ents into a dict
def pack_ents(raw_ents: tuple):
    temp_dict = {}
    for ent in raw_ents:
        if ent.label_ not in temp_dict:
            temp_dict[ent.label_] = []
        temp_dict[ent.label_].append(ent)
    print(temp_dict)
        
    return temp_dict        
    
def linker():
    # audio = asr_caller()
    audio = 'get the derivative of <expression> using chain rule'
    doc = NLP_PIPELINE(audio)
    
    result = structure_ents(pack_ents(doc.ents))
    print(result)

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
linker()