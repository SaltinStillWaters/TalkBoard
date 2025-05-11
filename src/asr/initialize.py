"""
**You do not to call any function. All inits are done elsewhere**

    Encapsulates all initializations needed by the ASR.
    Only `init_VOSK()` is intended for use outside this module.
"""

import queue
import os
import zipfile
import gdown
import sys

from config import HIDE_VOSK_LOGS
if HIDE_VOSK_LOGS:
    from vosk import SetLogLevel
    SetLogLevel(-1)
    
from utils.text_utils import *
from vosk import KaldiRecognizer, Model
from pathlib import Path

# Only allows init_VOSK() to be exported outside this module
__all__ = ['init_VOSK']

# Path to the current ASR module
_ASR_DIR = Path(__file__).resolve().parent
# Directory to store downloaded/extracted models
_DEST_DIR = _ASR_DIR / "models"


def init_VOSK(model_name='en-us-0.22-lgraph', samplerate=16000, is_verbose=False, grammar_filename=None):
    """
    Public function that initializes a VOSK ASR model. Downloads the model if it does not exist locally.

    Args:
        model_name (str, optional): Name of the VOSK model to be used. Defaults to 'en-us-0.22-lgraph'.
        samplerate (int, optional): The expected audio sample rate (in Hz). Defaults to 16000.
        is_verbose (bool, optional): If True, the recognizer returns word-level output with timestamps and confidence.
                                     Defaults to False.
        grammar_filename (str, optional): Path to a JSON grammar file used to limit recognition vocabulary.
                                          If None, the model uses free-form recognition. Defaults to None.

    Raises:
        Exception: If the grammar file is not found or an invalid model is specified.

    Returns:
        Tuple[KaldiRecognizer, queue.Queue]: An initialized KaldiRecognizer and an audio queue.
    """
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
    """
    Checks if the specified VOSK model exists locally. Downloads and extracts it from Google Drive if missing.

    Args:
        model_name (str): The name identifier of the VOSK model.

    Raises:
        Exception: If the model name is not mapped to a Google Drive ID.
    """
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

        gdown.download(f"https://drive.google.com/uc?id={file_id}", str(ZIP_FILE), quiet=False)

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
    """
    Internal helper to create and configure a KaldiRecognizer with the specified settings.

    Args:
        model (vosk.Model): The VOSK ASR model instance.
        samplerate (int): The audio input sample rate in Hz.
        is_verbose (bool): Whether to include word-level metadata in output.
        grammar (str or None): A JSON string defining grammar constraints, or None for free-form.

    Returns:
        Tuple[KaldiRecognizer, queue.Queue]: A configured KaldiRecognizer and a queue to hold audio chunks.
    """
    model_args = [model, samplerate]
    if grammar:
        model_args.append(grammar)

    rec = KaldiRecognizer(*model_args)
    rec.SetWords(is_verbose)  # Enables detailed output if verbose

    q = queue.Queue()  # Audio data queue for feeding into recognizer

    return rec, q
