'''
THIS IS THE ONLY MODULE YOU NEED IN spacy_pipeline/
'''
import spacy

from spacy_pipeline.ner.initialize import *

def init_pipeline(ner_model_name='22k_1-1988'):
    NLP_PIPELINE = spacy.blank('en')
    
    init_NER(NLP_PIPELINE, ner_model_name)
    # add dep parser init
    
    return NLP_PIPELINE