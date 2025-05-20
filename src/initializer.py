'''
THIS IS THE INITIALIZER FOR ALL MODELS:
    ASR, NER, DEP_PARS, ETC...
FEEL FREE TO SUPPLY ARGUMENTS IN THE FUNCTION CALLS.
IF YOU ARE GOINF TO IMPORT THIS MODULE, IMPORT ONLY
    THE NEEDED VARIABLES
'''

from asr.initialize import init_VOSK
from spacy_pipeline.initialize import init_pipeline

        
## Backend (Important)
ASR_REC, ASR_QUEUE = None, None
NLP_PIPELINE = None


# This will not take in params.
# Manually set the params of each initializer inside the func body
def global_initialize(progress_manager):
    global ASR_QUEUE, ASR_REC, NLP_PIPELINE
    
    #ASR_REC, ASR_QUEUE = init_VOSK(progress_manager, grammar_filename='utils/vosk_grammar.txt')
    
    #NLP_PIPELINE = init_pipeline(progress_manager)