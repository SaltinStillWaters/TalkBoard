# TalkBoardGUI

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