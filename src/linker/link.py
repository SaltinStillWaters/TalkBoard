# NOTE: SHOULD HAVE ITS OWN INITIALIZER
from initializer import NLP_PIPELINE
from .get_command import *
from .get_target import *

'''
Groups the commands according to argument type.
Similar groups require similar arguments
'''
cmd2arg_type = {
    'differentiate': -4,

    'integrate': -3,

    'graph': -2,
    
    'setup': -1,
    'setup_integrate': -1,
    'setup_differentiate': -1,
    
    'square': 0,
    'cube': 0,
    'squareroot': 0,
    'cuberoot': 0,
    'simplify': 0,
    'product_rule': 0,
    'quotient_rule': 0,
    'power_rule': 0,
    'chain_rule': 0,
    'simplify': 0,
    
    ##==========> HERE
    'execute_differentiation': 0,
    'execute_integration': 0,
    
    'integrate_with_steps': 0,
    'next_integration_step': 0,
    'all_integration_steps': 0,
        
    'add': 1,
    'sub': 1,
    'mult': 1,
    'div': 1,
    'exponentiate': 1,
    
    'transpose_term': 2,
    'transpose_all': 2,
}

ALLOW_SYMPY_EXCEPT = False

def linker(board, audio_text: str, math_expr_eq_list: list[dict]):
    doc = NLP_PIPELINE(audio_text)
    
    command, packed_ents = get_command(doc.ents, audio_text)

    try:
        target_indices, target_types = get_target(command['ent'], packed_ents['exp_eq'])
        targets = [math_expr_eq_list[x]['text'] for x in target_indices] # add checker
    except KeyError as ex:
        target_indices = []
        target_types = []
        targets = []
        print('Warning: no target expr/eqs. (Ignore if not needed)', ex)
        
        
    match cmd2arg_type.get(command.get('text'), None):
        case 0:
            board.modify_math_ent([command['text']], 0)
        case 1:
            if targets:  # check that there's at least 1 target 
                board.modify_math_ent([command['text'], targets[0]], 0)
            else:
                print('Fatal: No targets, when target should be 1')
        case 2:
            direction = get_direction(command['ent'], packed_ents.get('command_attribute', []))
            expr = get_first_expr(targets, target_types)

            # falls back to '_term' if expr is present
            # can be changed if you think '_all' takes precedence
            command['text'] = 'transpose_term' if expr else command['text']
            
            if command['text'] == 'transpose_term':
                board.modify_math_ent([command['text']])
            elif command['text'] == 'transpose_all':
                board.modify_math_ent([command['text'], direction], 0)

        case -1: #setup
            targets, target_types = get_args_setup(targets, target_types, math_expr_eq_list)
            command['text'] = command['text'][6:] #removes '_setup' so command['text'] can be used directly for modify_math_ent 
            
            eq = get_first_eq(targets, target_types)
            expr = get_first_expr(targets, target_types)
            
            match command['text']:
                case '': # blank because 'setup' was removed above
                    if eq:
                        board.add_math_ent(eq)
                    else:
                        print('CANNOT DO. EXPECTS AN EQ, GOT AN EXPR')
                case _: # for integrate and derive
                    if eq:
                        board.add_math_ent(eq)
                    else:
                        print('CANNOT DO. EXPECTS AN EQ, GOT AN EXPR')
                    
                    if expr:
                        board.modify_math_ent([command['text'], expr], 0)
                    else:
                        board.modify_math_ent([command['text']], 0)
                        
        case -2: # graphing
            board.add_graph()

        case -3: # integration
            ALLOW_SYMPY_EXCEPT = True
            board.modify_math_ent([command['text']], 0)
            
            ALLOW_SYMPY_EXCEPT = False
            command['text'] = 'execute_' + command['text']
            board.modify_math_ent([command['text']], 0)
        
        case -4: # differentiation
            ALLOW_SYMPY_EXCEPT = True
            expr = get_first_expr(targets, target_types)
            if expr:
                board.modify_math_ent([command['text'], expr], 0)
            else:
                board.modify_math_ent([command['text']], 0)
            
            if not ALLOW_SYMPY_EXCEPT:
                command['text'] = 'execute_' + command['text']
                board.modify_math_ent([command['text']], 0)
            ALLOW_SYMPY_EXCEPT = False

        case _:
            print('Invalid/No command found:', command['text'])

def get_args_setup(targets: list[str], target_types: list[str], math_expr_eq_list):
    # Prevents mutation of args
    targets = targets.copy()
    target_types = target_types.copy()
    
    math_expr = next((x['text'] for x in math_expr_eq_list if x['type'] == 'expression'), None)
    if math_expr:
        # we only want a term here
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

def get_first_eq(targets: list[str], target_types: list[str]):
    for x, type in enumerate(target_types):
        if type == 'equation':
            return targets[x]
    return None

def get_first_expr(targets: list[str], target_types: list[str]):
    for x, type in enumerate(target_types):
        if type == 'expression':
            return targets[x]
    return None