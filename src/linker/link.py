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
    'setup_integrate': -1,
    'setup_differentiate': -1,
    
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
    
    'transpose_term': 2,
    'transpose_all': 2,
}

temp = [
    {'text': 'x', 'type': 'expression'},
    {'text': 'y=x*sin(x)', 'type': 'equation'},
]

def linker(board, audio, math_expr_eq_list):
    # audio = asr_caller()
    doc = NLP_PIPELINE(audio)
    
    command, packed_ents = get_command(doc.ents, audio)
    print('packed ents:', packed_ents)
    print('extracted command:', command)

    try:
        target_indices, target_types = get_target(command['ent'], packed_ents['exp_eq'])
        targets = [math_expr_eq_list[x]['text'] for x in target_indices] # add checker
        targets = targets if targets else []
    except Exception as ex:
        target_indices = []
        target_types = []
        targets = []
        print('Warning: no target expr/eqs. (Ignore if not needed)', ex)
        
        
    match total_targets.get(command['text'], 0):
        case 0:
            print('CASE 0\n')
            board.modify_math_ent([command['text']], 0)
        case 1:
            print('CASE 1\n')
            if targets:  # safe check for at least one target
                board.modify_math_ent([command['text'], targets[0]], 0)
            else:
                print('Fatal: No targets, when target should be 1')
        case 2:
            print('CASE 2\n')
            direction = get_attributes(command['ent'], packed_ents['command_attribute'])[0]
            expr = get_first_expr(targets, target_types)

            if expr:
                command['text'] = 'transpose_term'
            
            if command['text'] == 'transpose_term':
                board.modify_math_ent([command['text']])
            elif command['text'] == 'transpose_all':
                board.modify_math_ent([command['text'], direction], 0)

        case -1: #setup
            print('CASE -1\n')
            targets, target_types = get_args_setup(targets, target_types, math_expr_eq_list)
            command['text'] = command['text'][6:] #removes '_setup' so command['text'] can be used directly for modify_math_ent 
            
            eq = get_first_eq(targets, target_types)
            expr = get_first_expr(targets, target_types)
            
            match command['text']:
                case '': # blank because 'setup' was removed above
                    if eq:
                        print('setup > eq')
                        board.add_math_ent(eq)
                    else:
                        print('CANNOT DO. EXPECTS AN EQ, GOT AN EXPR')
                case _: #for integrate and derive
                    if eq:
                        print('def > eq')
                        board.add_math_ent(eq)
                    else:
                        print('CANNOT DO. EXPECTS AN EQ, GOT AN EXPR')
                    
                    if expr:
                        print('def > expr')
                        board.modify_math_ent([command['text'], expr], 0)
                    else:
                        print('def > !expr')
                        print('latest command:', command)
                        board.modify_math_ent([command['text']], 0)

def get_first_eq(targets, target_types):
    for x, type in enumerate(target_types):
        if type == 'equation':
            return targets[x]
    return None

def get_first_expr(targets, target_types):
    for x, type in enumerate(target_types):
        if type == 'expression':
            return targets[x]
    return None
    
def get_args_setup(targets, target_types, math_expr_eq_list):
    math_expr = next((x['text'] for x in math_expr_eq_list if x['type'] == 'expression'), None)
    if math_expr:
        math_expr = math_expr if len(math_expr) == 1 else None
    
    math_eq = next((x['text'] for x in math_expr_eq_list if x['type'] == 'equation'), None)

    if len(targets) == 0:
        if math_expr:
            targets.append(math_expr)
            target_types.append('expression')
        if math_eq:
            targets.append(math_eq)
            target_types.append('equation')
    elif len(targets) == 1:
        if target_types[0] == 'expression' and math_eq:
            targets.append(math_eq)
            target_types.append('equation')
        elif target_types[0] == 'equation' and math_expr:
            targets.append(math_expr)
            target_types.append('expression')
    
    if len(targets) >= 2:
        if target_types[0] == 'equation' and target_types[1] == 'expression':
            targets[0], targets[1] = targets[1], targets[0]
    return targets, target_types    

# def setup_helper(command, targets, target_types, math_expr_eq_list):
#     if len(targets) == 0: 
#         targets.append(math_expr_eq_list[0]['text'])
#         target_types.append(math_expr_eq_list[0]['type'])
#     if len(targets) <= 1: #safe checking
#         targets.append(math_expr_eq_list[1]['text'])
#         target_types.append(math_expr_eq_list[1]['type'])
    
#     if target_types[0] == 'equation' and target_types[1] == 'expression':
#         targets[0], targets[1] = targets[1], targets[0]
    
#     match command['text']:
#         case 'setup': #handle as it only takes 1 argument
#             board.add_math_ent(targets[0])
#         case _: 
#             command['text'] = command['text'][6:] #remove 'setup_'
#             print(command['text'])
#             board.add_math_ent(targets[1])
#             board.modify_math_ent([command['text'], targets[0]], 0)
    
    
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