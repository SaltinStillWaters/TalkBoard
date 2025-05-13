import re

from initializer import NLP_PIPELINE

__all__ = ['get_command']

_cmd2op = {
    'setup': re.compile(r'\b(say|have|define|write|set|lets)\b|(?<!let us\s)\blet\b'),
    'graph': re.compile(r'\b(graph|draw|plot|illustrate)\b'),
    
    'add': re.compile(r'\b(add|sum|plus)\b'),
    'sub': re.compile(r'\b(subtract|minus|difference)\b'),
    'mult': re.compile(r'\b(times|multiply)\b'),
    'div': re.compile(r'\b(divide|over)\b'),
    'raise_to': re.compile(r'\braise\b'),
    'square': re.compile(r'\bsquare\b'),
    'cube': re.compile(r'\bcube\b'),
    'squareroot': re.compile(r'\bsquare +root\b'),
    'cuberoot': re.compile(r'\bcube +root\b'),
    'transpose': re.compile(r'\btranspose\b|\btrans'),
    'factor': re.compile(r'\bfactor\b'),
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

all_qualifiers = re.compile(r'\b(all|whole|entire|complete|everything)\b')

# maps the command from the voice input to the sympy command
def get_command(doc_ents, text: str):
    packed_ents = _pack_ents(doc_ents)
    result = {}
    
    for command in packed_ents.get('command', []):
        for cmd_type, pattern in _cmd2op.items():
            if pattern.search(command.text):
                result['text'] = cmd_type
                result['ent'] = command
                break
        if result and not 'no_method' in result['text']: #allow no_method to be overwritten
            break
            
    if not result or 'no_method' in result['text']:
        for method in packed_ents.get('method', []):
            for cmd_type, pattern in _cmd2op.items():
                if pattern.search(method.text):
                    result['text'] = cmd_type
                    result['ent'] = method
                    break
            if result and not 'no_method' in result['text']:
                break
    
    if 'text' not in result:
        return {}, packed_ents
    
    if result['text'] == 'setup':
        if _cmd2op['derivative_no_method'].search(text):
            result['text'] += '_differentiate'
        elif _cmd2op['integrate_no_method'].search(text):
            result['text'] += '_integrate'
    elif result['text'] == 'transpose':
        if all_qualifiers.search(text):
            result['text'] += '_all'
        else:
            result['text'] += '_term'
    
    return result, packed_ents
        
# Packs ents from doc.ents into a dict
def _pack_ents(doc_ents: tuple):
    temp_dict = {}
    for ent in doc_ents:
        label = 'exp_eq' if ent.label_ in ('expression', 'equation') else ent.label_
        if label not in temp_dict:
            temp_dict[label] = []
        temp_dict[label].append(ent)
    
    return temp_dict      