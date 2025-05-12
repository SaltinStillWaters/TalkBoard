# NOTE: SHOULD HAVE ITS OWN INITIALIZER
import re
# import initializer

from initializer import NLP_PIPELINE
from utils.text_utils import *
from spacy import displacy
from .get_command import *
from .get_target import *
# from asr.caller import asr_caller

total_targets = {
    'setup': -1,
    
    'square': 0,
    'cube': 0,
    'squareroot': 0,
    'cuberoot': 0,
    'simplify': 0,
    'execute_differentiation': 0,
    'product_rule': 0,
    'quotient_rule': 0,
    'power_rule': 0,
    'chain_rule': 0,
    'execute_integration': 0,
    'integrate_with_steps': 0,
    'next_integration_step': 0,
    'all_integration_steps': 0,
        
    'add': 1,
    'sub': 1,
    'mult': 1,
    'div': 1,
    'exponentiate': 1,
    'integrate': 1,
    'differentiate': 1,
    'transpose_term': 1,
    
    # transpose_all
}

def linker(): # board, math_expr_eq_list
    # audio = asr_caller()
    audio = "lets say we have the integral with respect to <expression> of <equation>"
    doc = NLP_PIPELINE(audio)
    
    command, packed_ents = get_command(doc.ents, audio)
    print(command, packed_ents)

    target_indices = get_target(command['ent'], packed_ents['exp_eq'])
    # targets = [math_expr_eq_list[x] for x in target_indices]
    
    # match total_targets[command.text]:
    #     case 0:
    #         board.modify_math_ent([command.text], 0)
    #     case 1:
    #         board.modify_math_ent([command.text] + targets[0], 0)
            

# linker(None)
    
    
    
def test():
    texts = read_jsonl('src/sample.jsonl')
    for x, text in enumerate(texts):
        doc = NLP_PIPELINE(text['text'])
        
    #     html = displacy.render(doc, style='dep')
    #     with open(f"output_dep_{x}.html", "w", encoding="utf-8") as f:
    #         f.write(html)
    #     # Dependency Parsing
    #     print("=================================================================")
    #     for token in doc:
    #         print(f"{token.text:<12} {token.dep_:<10} {token.head.text:<12} {token.pos_:<6}")
            
    ## Show results of nlp pipeline
    # Dependency Parsing
    # print("Dependency Parse:")
    # for token in doc:
    #     print(f"{token.text:<12} {token.dep_:<10} {token.head.text:<12} {token.pos_:<6}")

        # Named Entity Recognition
        print("\nNamed Entities:")
        for ent in doc.ents:
            print(f"{ent.text:<20} {ent.label_:<10}")
    
linker()