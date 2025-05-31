'''
USED TO GET THE TRUE COMMAND IN A SENTENCE
'''
import re

__all__ = ['get_command']

'''
Patterns that map the spoken command to its equivalent
    in the sympy layer.
'_no_method' is suffixed to continue finding a more
    specific command
'''
_raw_patterns = {
    'apply_no_method': r'(apply|use)',
    'setup_no_method': r'\b(let|lets)\b',
    'setup': r'\b(say|have|define|write|set)\b',
    'graph': r'\b(graph|draw|plot|illustrate|redraw)\b',
    
    'add': r'\b(add|sum|plus)\b',
    'sub': r'\b(subtract|minus|difference)\b',
    'mult': r'\b(times|multiply)\b',
    'div': r'\b(divide|over)',
    'raise_to': r'\braise\b',
    'square': r'\bsquare\b',
    'cube': r'\bcube\b',
    'squareroot': r'\bsquare\s*root\b',
    'cuberoot': r'\bcube\s*root\b',
    'transpose': r'\btrans',
    'factor_out': r'\bfactor out\b',
    
    'product_rule': r'\bproduct\s*(rule)?\b',
    'quotient_rule': r'\bquotient\s*(rule)?\b',
    'power_rule': r'\bpower\s*(rule)?\b',
    'chain_rule': r'\bchain\s*(rule)?\b',
    'exponential_rule': r'\b(exponential|exponent)\s*(rule)?\b', #no exponent rule?
    
    'simplify_no_method': r'\bsimplify\b',
    'differentiate_no_method': r'\b(deriv|differenti)',
    'integrate_no_method': r'\b(integra)',
    
    'switch': r'switch',
    'next_integration_step': r'\b(proceed|step)\b',
    'all_integration_steps': r'\b(display all|skip)\b',
    'undo': r'undo',
    'redo': r'redo',
    'confirm': r'confirm|yes',
    'cancel': r'cancel|\bno\b',
    'distribute': r'distribute',
}

# Compiles the regexes in _raw_patterns
_cmd2op = {key: re.compile(val, re.IGNORECASE) for key, val in _raw_patterns.items()}

# Used to know tranposition of expr vs whole side
_all_qualifiers = re.compile(r'\b(all|whole|entire|complete|everything)\b')

# maps the command from the voice input to the sympy command
def get_command(doc, doc_ents: tuple, text: str):
    packed_ents = _pack_ents(doc_ents)
    result = {}
    
    for cmd_ent in packed_ents.get('command', []):
        print(cmd_ent)
        for cmd_type, pattern in _cmd2op.items():
            if cmd_ent.text == 'rule':
                cmd_ent = expand_ent_with_previous(cmd_ent)
            # print(cmd_type, cmd_ent.text)
            if pattern.search(cmd_ent.text):
                result['text'] = cmd_type
                result['ent'] = cmd_ent
                # if cmd_type.endswith('_rule'):
                #     result['text'] += '_rule'
                # if cmd_type == 'apply' or cmd_type == 'use':
                #     result['text'] += '_no_method'
                # else:
                #     break
                break
            # print('did not go')
        if result and 'no_method' not in result['text']: #allow no_method to be overwritten
            break
            
    if not result or 'no_method' in result['text']:
        for method_ent in packed_ents.get('method', []):
            if method_ent.text == 'rule':
                method_ent = expand_ent_with_previous(method_ent)
            for cmd_type, pattern in _cmd2op.items():
                if pattern.search(method_ent.text):
                    result['text'] = cmd_type
                    result['ent'] = method_ent
                    # if cmd_type.endswith('_rule'):
                    #     result['text'] += '_rule'
                    break
            if result and 'no_method' not in result['text']:
                break
    
    # Early return, since no command found
    if not result:
        if _cmd2op['switch'].search(text):
            result['text'] = 'switch'
            result['ent'] = get_span(doc, 'switch')
        elif _cmd2op['undo'].search(text):
            result['text'] = 'undo'
            result['ent'] = get_span(doc, 'undo')
        elif _cmd2op['redo'].search(text):
            result['text'] = 'redo'
            result['ent'] = get_span(doc, 'redo')
        elif _cmd2op['confirm'].search(text):
            result['text'] = 'confirm'
            result['ent'] = get_span(doc, 'confirm')
        elif _cmd2op['cancel'].search(text):
            result['text'] = 'cancel'
            result['ent'] = get_span(doc, 'cancel')

        
        elif _cmd2op['simplify_no_method'].search(text):
            result['text'] = 'simplify'
            result['ent'] = get_span(doc, 'simplify_no_method')
        elif _cmd2op['differentiate_no_method'].search(text):
            result['text'] = 'setup_differentiate'
            result['ent'] = get_span(doc, 'differentiate_no_method')
        elif _cmd2op['integrate_no_method'].search(text):
            result['text'] = 'setup_integrate'
            result['ent'] = get_span(doc, 'integrate_no_method')
        
        elif _cmd2op['cuberoot'].search(text):
            result['text'] = 'cuberoot'
            result['ent'] = get_span(doc, 'cuberoot')
        elif _cmd2op['squareroot'].search(text):
            result['text'] = 'squareroot'
            result['ent'] = get_span(doc, 'squareroot')
        elif _cmd2op['raise_to'].search(text):
            result['text'] = 'raise_to'
            result['ent'] = get_span(doc, 'raise_to')
        elif _cmd2op['distribute'].search(text):
            result['text'] = 'distribute'
            result['ent'] = get_span(doc, 'distribute')
            
        elif _cmd2op['transpose'].search(text):
            if _all_qualifiers.search(text):
                result['text'] = 'transpose_all'
            else:
                result['text'] = 'transpose_term'
            result['ent'] = get_span(doc, 'transpose')
        
        elif _cmd2op['all_integration_steps'].search(text):
            result['text'] = 'all_integration_steps'
        elif _cmd2op['next_integration_step'].search(text):
            result['text'] = 'next_integration_step'
            
        print('EARLY command:', result, 'packed ents:', packed_ents)
        return result, packed_ents
    
    # Special cases:
    if not result['text'] == 'setup':
        if _cmd2op['switch'].search(text):
            result['text'] = 'switch'
            result['ent'] = get_span(doc, 'switch')
        elif _cmd2op['undo'].search(text):
            result['text'] = 'undo'
            result['ent'] = get_span(doc, 'undo')
        elif _cmd2op['redo'].search(text):
            result['text'] = 'redo'  
            result['ent'] = get_span(doc, 'redo')
            
        elif result['text'] == 'transpose':
            if _all_qualifiers.search(text):
                result['text'] = 'transpose_all'
            else:
                result['text'] = 'transpose_term'
                
        elif result['text'] == 'square':
            if _cmd2op['squareroot'].search(text):
                result['text'] += 'root'
        elif result['text'] == 'cube':
            if _cmd2op['cuberoot'].search(text):
                result['text'] += 'root'
        elif result['text'] == 'distribute':
            if _cmd2op['distribute'].search(text):
                result['text'] = 'distribute'

        elif _cmd2op['confirm'].search(text):
            result['text'] = 'confirm'
            result['ent'] = get_span(doc, 'confirm')
        elif _cmd2op['cancel'].search(text):
            result['text'] = 'cancel'
            result['ent'] = get_span(doc, 'cancel')

    if 'setup' in result['text']:
        print('setup')
        if _cmd2op['differentiate_no_method'].search(text):
            result['text'] = 'setup_differentiate'
        elif _cmd2op['integrate_no_method'].search(text):
            result['text'] = 'setup_integrate'
            
    if result['text'].endswith('_no_method'):
            result['text'] = result['text'].removesuffix('_no_method')
            
    print('command:', result, 'packed ents:', packed_ents)
    return result, packed_ents

def expand_ent_with_previous(ent):
    if ent.start == 0:
        return ent
    return ent.doc[ent.start - 1 : ent.end]

def get_span(doc, pattern_key: str):
    pattern = _raw_patterns.get(pattern_key)
    print('******', pattern, _raw_patterns.get(pattern_key), pattern_key)
    if not pattern:
        return None
    
    matched = re.search(pattern, doc.text, flags=re.IGNORECASE)
    if matched:
        return doc.char_span(matched.start(), matched.end(), alignment_mode="expand")
    return None

# Packs ents from doc.ents into a dict
def _pack_ents(doc_ents: tuple):
    temp_dict = {}
    for ent in doc_ents:
        label = 'exp_eq' if ent.label_ in ('expression', 'equation') else ent.label_
        if label not in temp_dict:
            temp_dict[label] = []
        temp_dict[label].append(ent)
    
    return temp_dict      