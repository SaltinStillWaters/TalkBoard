# TalkBoardGUI

Voice-controlled math whiteboard (Python, PyQt5, Vosk speech recognition).
Quick start: see **Running on Linux** below, or the Windows venv steps that follow.

## Setting up Virtual Environment
Environments will be ignored by git.

However, you should still create one using:
  'py -m venv {directory_name}' (exclude the brackets)

The environment directory MUST end in: 'env', 'ENV', or '.env'

After creating the virtual environment (venv), activate it using:
  'cd {path\to\project}' (this is the parent folder of 'src/' or the root)
  '{env_name}\Scripts\activate'
Specific instructions may be different depending on your shell

After activating it, execute the command:
  'pip install -r requirements.txt' (you must be at the root directory)
                    or
  'pip install -r {path\to\requirements.txt}'

Congratulations, you can now run src/main.py!

## Installing external libraries
To install external libraries, make sure that the venv is  activated

Once activated, simply install the libraries using:
  'pip install {libs}'

If you are sure that the library will be used, update the requirements.txt by:
  'cd {path\to\root}'
  'pip freeze > requirements.txt'

## Updating your VENV
If a problem occurs due to imports, try updating your VENV using:
  'cd {path\to\root}'
  'pip install requirements.txt'
              or
  'pip install -r {path\to\requirements.txt}'
## Running on Linux
`requirements.txt` is UTF-16 encoded (Windows `pip freeze`); `requirements-linux.txt` is the same list in UTF-8.
Use Python 3.12 (newer versions lack wheels for the pinned packages):
```bash
python3.12 -m venv .venv
.venv/bin/pip install --extra-index-url https://download.pytorch.org/whl/cpu -r requirements-linux.txt
cd src && ../.venv/bin/python main.py
```
On first launch it downloads the VOSK speech model (~130 MB) and the NER model (~245 MB).
Voice input needs PortAudio (`sudo dnf install portaudio` on Fedora).
