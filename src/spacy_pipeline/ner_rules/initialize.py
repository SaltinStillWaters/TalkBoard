import os
import sys

from pathlib import Path

__all__ = ['add_rule_based_ner']

root_dir = Path(sys.executable).parent if hasattr(sys, 'frozen') else None

_CURR_DIR = Path(__file__).resolve().parent if root_dir is None else root_dir / "spacy_pipeline" / "ner_rules"
_RULES_DIR = _CURR_DIR / "builder" / "rules.txt"

def build(rules_file=_RULES_DIR):
    with open(rules_file, 'r', encoding='utf-8') as f:
        text = f.read()
    
    final_patterns = []
    for ent_type in text.split('>>>'):
        label = None
        for line in ent_type.split('\n'):
            line = line.strip()
            if not line:
                continue
            
            if line[0] == '#':
                continue
            
            if label == None:
                label = line
                continue
            
            line = line[line.index("[")+1 : ]
            line = line[ : line.index("]")]
            line = line.replace("'", "")
            line = line.replace('"', "")
            line += ','
            
            for pattern in line.split(','):
                pattern = pattern.strip()
                pattern_to_add = []
                for token in pattern.split():
                    pattern_to_add.append({
                        'LOWER': token
                    })
                
                if len(pattern_to_add) <= 0:
                    continue
                
                final_patterns.append({
                    'label': label,
                    'pattern': pattern_to_add
                })
            
    # print(final_patterns)
    return final_patterns

def add_rule_based_ner(pipeline):
    patterns = build()
    ruler = pipeline.add_pipe('entity_ruler', config={'overwrite_ents': False})
    ruler.add_patterns(patterns)