import spacy
import sys
from pathlib import Path

# Path to the current ASR module
root_dir = Path(sys._MEIPASS) if hasattr(sys, 'frozen') else None

_CURR_DIR = Path(__file__).resolve().parent if root_dir is None else root_dir / 'spacy_pipeline' / 'dep_parser'

def load_parser(parser_tagger_path='dep_parse'):
    return spacy.load(_CURR_DIR / parser_tagger_path)


## Saving parser, tagger
# full = spacy.load('en_core_web_sm')
# nlp = spacy.blank('en')
# nlp.add_pipe('tagger', source=full)
# nlp.add_pipe('parser', source=full)

# nlp.to_disk('parser_tagger')