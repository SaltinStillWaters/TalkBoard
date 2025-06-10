'''
THIS IS THE ONLY MODULE YOU NEED IN spacy_pipeline/
'''
from spacy_pipeline.dep_parser.initialize import *
from spacy_pipeline.ner.initialize import *
from spacy_pipeline.ner_rules.initialize import *

def init_pipeline(progress_manager, ner_model_name='23k_best'):
    progress_manager.update_message('Loading Dependency Parser...')
    progress_manager.update_progress(38, 1, 2)
    NLP_PIPELINE = load_parser()
    
    init_NER(progress_manager, NLP_PIPELINE, ner_model_name)
    add_rule_based_ner(NLP_PIPELINE)
    
    # print(NLP_PIPELINE.pipe_names)
    # print(NLP_PIPELINE.pipeline)
    return NLP_PIPELINE