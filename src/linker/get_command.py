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

## If you update this, make sure to also update spacy_pipeline/ner_rules/rules.txt
_raw_patterns = {
    'apply_no_method': ['apply', 'use'],
    'setup_no_method': ['let', 'lets'],
    'setup': ['say', 'have', 'define', 'write', 'set'],
    'graph': ['graph', 'draw', 'plot', 'illustrate', 'redraw'],

    'add': ['add', 'sum', 'plus'],
    'sub': ['subtract', 'minus', 'difference'],
    'mult': ['times', 'multiply'],
    'div': ['divide', 'over'],
    'raise_to': ['raise'],
    'square': ['square'],
    'cube': ['cube'],
    'squareroot': ['square root'],
    'cuberoot': ['cube root'],
    'transpose': ['transpose'],
    'factor_out': ['factor out'],

    'product_rule': ['product', 'product rule'],
    'quotient_rule': ['quotient', 'quotient rule'],
    'power_rule': ['power', 'power rule'],
    'chain_rule': ['chain', 'chain rule'],
    'exponential_rule': ['exponential', 'exponent', 'exponential rule', 'exponent rule'],

    'simplify_no_method': ['simplify'],
    'differentiate_no_method': ['derive', 'differentiate', 'derivative', 'differentiation'],
    'integrate_no_method': ['integral', 'integrate', 'integration'],

    'switch': ['switch'],
    'next_integration_step': ['proceed', 'step'],
    'all_integration_steps': ['display all', 'skip'],
    'undo': ['undo'],
    'redo': ['redo'],
    'confirm': ['confirm', 'yes'],
    'cancel': ['cancel', 'no'],
    'distribute': ['distribute'],
}

_all_qualifiers = re.compile(r'\b(all|whole|entire|complete|everything)\b')

def _build_cmd2op(patterns):
    result = {}
    for key, vals in patterns.items():
        regex = r'\b('
        for val in vals:
            regex += f'{val}|'
        if regex[-1] == '|':
            regex = regex[:-1]
        regex += r')\b'
        
        result[key] = re.compile(regex, re.IGNORECASE)
    return result

def _build_reverse_patterns(patterns):
    result = {}
    for key, vals in patterns.items():
        for val in vals:
            result[val] = key
    return result
    
_cmd2op = _build_cmd2op(_raw_patterns)
_reverse_pattern = _build_reverse_patterns(_raw_patterns)

def get_command(doc, doc_ents: tuple, text: str):
    print('\nINITIAL ENTS:', doc_ents)
    packed_ents = _pack_ents(doc_ents)
    result = {}
    
    for cmd_ent in packed_ents.get('command', []):
        result['ent'] = cmd_ent
        result['text'] = _reverse_pattern.get(cmd_ent.text)
        
        text = result.get('text')
        if text and not text.endswith('no_method'): #allow no_method to be overwritten
            break
    
    text = result.get('text')
    if not text or text.endswith('no_method'):
        for method_ent in packed_ents.get('method', []):
            result['ent'] = method_ent
            result['text'] = _reverse_pattern.get(method_ent.text)

            #used to short circuit if bellow (otherwise it doesnt short circuit)
            text = result.get('text') 
            if text and not text.endswith('no_method'):
                break
    
    # Early return, since no command found
    if not result.get('text'):
        print('no ents found in get_command')
        return result, packed_ents
    
    # Special cases:            
    if result['text'] == 'transpose':
        if _all_qualifiers.search(text):
            result['text'] = 'transpose_all'
        else:
            result['text'] = 'transpose_term'
                
    if 'setup' in result['text']:
        if _cmd2op['differentiate_no_method'].search(text):
            result['text'] = 'setup_differentiate'
        elif _cmd2op['integrate_no_method'].search(text):
            result['text'] = 'setup_integrate'
            
    if result['text'].endswith('_no_method'):
            result['text'] = result['text'].removesuffix('_no_method')
            
    # print('command:', result, 'packed ents:', packed_ents)
    return result, packed_ents

def expand_ent_with_previous(ent):
    if ent.start == 0:
        return ent
    return ent.doc[ent.start - 1 : ent.end]

# Packs ents from doc.ents into a dict
def _pack_ents(doc_ents: tuple):
    temp_dict = {}
    for ent in doc_ents:
        label = 'exp_eq' if ent.label_ in ('expression', 'equation') else ent.label_
        if label not in temp_dict:
            temp_dict[label] = []
        temp_dict[label].append(ent)
    
    return temp_dict      