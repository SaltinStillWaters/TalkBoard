'''
THIS IS THE INITIALIZER FOR ALL MODELS:
    ASR, NER, DEP_PARS, ETC...
FEEL FREE TO SUPPLY ARGUMENTS IN THE FUNCTION CALLS.
IF YOU ARE GOINF TO IMPORT THIS MODULE, IMPORT ONLY
    THE NEEDED VARIABLES
'''

# from asr.initialize import init_VOSK
from spacy_pipeline.initialize import init_pipeline

## Backend (Important)
# ASR_REC, ASR_QUEUE = init_VOSK(grammar_filename='utils/vosk_grammar.txt')
NLP_PIPELINE = init_pipeline()


