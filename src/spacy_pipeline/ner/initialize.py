import os
import zipfile
import gdown
import sys

from spacy.language import Language
from pathlib import Path
from transformers import AutoTokenizer, AutoModelForTokenClassification, pipeline
from torch.cuda import is_available
_device = 0 if is_available() else -1

# Only allows init_VOSK() to be exported outside this module
__all__ = ['init_NER']

# Path to the current ASR module
root_dir = Path(sys.executable).parent if hasattr(sys, 'frozen') else None

_NER_DIR = Path(__file__).resolve().parent if root_dir is None else root_dir / "spacy_pipeline" / "ner"
# Directory to store downloaded/extracted models
_MODEL_DIR = _NER_DIR / "models"
_MODEL_DIR.mkdir(parents=True, exist_ok=True)

def init_NER(progress_manager, nlp_pipeline, model_name):
    try:
        _download_model(progress_manager, model_name)
        
        ner_model_path = _MODEL_DIR / model_name
        _add_ner_to_pipeline(progress_manager, nlp_pipeline, str(ner_model_path))
    except Exception as e:
        print(e, '\nTerminating program...')
        sys.exit(1)
        
def _download_model(progress_manager, model_name):
    """
    Checks if the specified NER model exists locally. Downloads and extracts it from Google Drive if missing.

    Args:
        model_name (str): The name identifier of the NER model.

    Raises:
        Exception: If the model name is not mapped to a Google Drive ID.
    """
    progress_manager.update_message(f'⏳ [Dependency Check] Checking if NER model: {model_name} exists locally...')
    progress_manager.update_progress(40, 1, 1.5)
    ZIP_FILE = _MODEL_DIR / f"{model_name}.zip"
    EXTRACTED_FOLDER = _MODEL_DIR / model_name
    
    os.makedirs(_MODEL_DIR, exist_ok=True)
    
    if not os.path.exists(EXTRACTED_FOLDER):
        progress_manager.update_message(f'Downloading NER model: {model_name}...')
        progress_manager.update_progress(55, 1, 1)
        
        print('🔴 [Check Status] NER model does not exist locally')

        GDRIVE_IDS = {
            '22k_1-1988': '1EMpnWuYwkyKxtzKEMisIw-fynGf-m22X',
            '23k_best': '1AbqmUl5RBAWMrh6bQFC0fh-HaYQQ4wO1'
        }

        print(f'Downloading NER model: {model_name}...')
        try:
            file_id = GDRIVE_IDS[model_name]
        except KeyError:
            raise Exception(f'❌ [Error] NER model: {model_name} does not exist')

        gdown.download(f"https://drive.google.com/uc?id={file_id}", str(ZIP_FILE), quiet=False, use_cookies=False)

        progress_manager.update_message('Extracting downloaded model...')
        progress_manager.update_progress(60, 1, 1)
        
        with zipfile.ZipFile(ZIP_FILE, 'r') as zip_ref:
            zip_ref.extractall(_MODEL_DIR)
        os.remove(ZIP_FILE)
        print('Model extracted')
    else:
        progress_manager.update_progress(60, 1, .1)
        print('🟢 [Check Status] NER model exists locally')

def _add_ner_to_pipeline(progress_manager, nlp_pipeline, ner_model_path):
    progress_manager.update_message('Integrating NER to pipeline')
    progress_manager.update_progress(65, 1, .5)
    
    # Loads your fine-tuned Hugging Face NER model
    model_path = ner_model_path
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForTokenClassification.from_pretrained(model_path)
    # Create the NER pipeline
    hf_ner = pipeline("ner", model=model, tokenizer=tokenizer, aggregation_strategy="simple", device=_device)
    @Language.factory("hf_ner_component")
    def create_hf_ner_component(nlp, name):
        def hf_ner_component(doc):
            results = hf_ner(doc.text)
            ents = []
            for r in results:
                start_char = r["start"]
                end_char = r["end"]
                label = r["entity_group"]
                span = doc.char_span(start_char, end_char, label=label, alignment_mode="expand")

                ## DEBUGGING
                # if span is None:
                #     print(f"Span failed: {r['word']} ({start_char}-{end_char})")
                if span is not None:
                    ents.append(span)
            doc.ents = ents
            return doc
        return hf_ner_component
    nlp_pipeline.add_pipe("hf_ner_component", last=True)

    
# nlp = spacy.blank('en')
# init_NER(nlp)
# a = time.time()
# doc = nlp("graph the function <equation>")
# b = time.time()
# print(b - a)
# print([(ent.text, ent.label_) for ent in doc.ents])