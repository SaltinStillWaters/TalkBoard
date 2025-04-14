from enum import Enum

class Voice_Mode(Enum):
    ALWAYS_ON = 0
    CLICK_TO_SPEAK = 1

voice_mode = Voice_Mode.CLICK_TO_SPEAK