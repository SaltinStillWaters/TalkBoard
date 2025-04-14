"""
    Encapsulates all initializations needed by the ASR.
    Only init_VOSK() is needed to be called
"""

import queue
import os
import zipfile
import gdown
import sys

from utils.text_utils import *
from vosk import KaldiRecognizer, Model
from pathlib import Path

# Only allows init_VOSK() to be exported outside this module
__all__ = ['init_VOSK']

# Output path for installed model
_ASR_DIR = Path(__file__).resolve().parent
_DEST_DIR = _ASR_DIR / "models"

def init_VOSK(model_name='en-us-0.22-lgraph', samplerate=16000, is_verbose=False, grammar_filename=None):
    try:
        _download_model(model_name)
        
        MODEL_PATH = os.path.join(_DEST_DIR, model_name)
        model = Model(MODEL_PATH)
        
        try:
            grammar = read_file(str(_ASR_DIR / f'{grammar_filename}')) if grammar_filename else None
        except FileNotFoundError:
            raise Exception(f'❌ [Error] Cannot find file: {grammar_filename} for VOSK grammar')
        return _load_model(model, samplerate, is_verbose, grammar)
    except Exception as e:
        print(e, '\nTerminating program...')
        sys.exit(1)
        
def _download_model(model_name):
    print(f'⏳ [Dependency Check] Checking if VOSK model: {model_name} exists locally...')
    
    ZIP_FILE = _DEST_DIR / f"{model_name}.zip"
    EXTRACTED_FOLDER = _DEST_DIR / model_name
    
    os.makedirs(_DEST_DIR, exist_ok=True)

    if not os.path.exists(EXTRACTED_FOLDER):
        print('🔴 [Check Status] VOSK model does not exist locally')
        
        GDRIVE_IDS = {
            'en-us-0.22-lgraph': '1iefAAiFmptCparuGyEiAVjyKtP3TodZW',
            'small-en-us-0.15': '1i0cjGezN2fhIdlG3kduCF8SOm2OIbsHI',
        }
        
        print(f'Downloading VOSK model: {model_name}...')
        try:
            file_id = GDRIVE_IDS[model_name]
        except KeyError:
            raise Exception(f'❌ [Error] VOSK model: {model_name} does not exist')
        
        gdown.download(f"https://drive.google.com/uc?id={file_id}", ZIP_FILE, quiet=False)

        print('Extracting downloaded model...')
        with zipfile.ZipFile(ZIP_FILE, 'r') as zip_ref:
            zip_ref.extractall(_DEST_DIR)
        os.remove(ZIP_FILE)
        print('Model extracted')
        
        os.rename(
            os.path.join(_DEST_DIR, f"vosk-model-{model_name}"),
            os.path.join(_DEST_DIR, f"{model_name}")
        )
    else:
        print('🟢 [Check Status] VOSK model exists locally')
        
def _load_model(model, samplerate, is_verbose, grammar):
    model_args = [model, samplerate]
    if grammar:
        model_args.append(grammar)
    
    rec = KaldiRecognizer(*model_args)    
    rec.SetWords(is_verbose) #simplifies output to transcribed text only
    q = queue.Queue()
    
    return rec, q