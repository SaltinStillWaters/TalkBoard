import spacy
from pathlib import Path

# Path to the current ASR module
_CURR_DIR = Path(__file__).resolve().parent

def load_parser(parser_tagger_path='dep_parse'):
    return spacy.load(_CURR_DIR / parser_tagger_path)




## Saving parser, tagger
# full = spacy.load('en_core_web_sm')
# nlp = spacy.blank('en')
# nlp.add_pipe('tagger', source=full)
# nlp.add_pipe('parser', source=full)

# nlp.to_disk('parser_tagger')