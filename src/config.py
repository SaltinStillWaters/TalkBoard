from enum import Enum

class Voice_Mode(Enum):
    ALWAYS_ON = 0
    CLICK_TO_SPEAK = 1
    HOLD = 2
    
voice_mode = Voice_Mode.CLICK_TO_SPEAK

## Config (Set as you want)
HIDE_VOSK_LOGS = True # hides logs in the terminal