import json
from datetime import datetime
from .math_ent_wrapper import MathEntWrapper

class BoardData:
    def __init__(self, math_ent_list = [], math_ent_seq = [], color_dict = {}, date_created = str(datetime.now()), date_modified = str(datetime.now()), current_math_ent_index = None, integ_start_index = None, integ_end_index = None, in_integ_steps = False, is_changed = False):
        # math_ent_list contains MathEnt objs
        self.current_math_ent_index = current_math_ent_index
        self.math_ent_list = math_ent_list
        # math_ent_seq contains tuple of index from math_ent_list (i) and index in history (j) - [i, j]
        self.math_ent_seq = math_ent_seq
        # color_dict contains color (RGB) mappings for each math_ent_list index
        self.color_dict = color_dict
        
        self.integ_start_index = integ_start_index
        self.integ_end_index = integ_end_index
        self.in_integ_steps = in_integ_steps
        
        self.__date_created = date_created
        self.__date_modified = date_modified
        
        self.is_changed = is_changed
        
    def get_math_ent_no(self):
        return len(self.math_ent_list)  
    
    def to_dict(self):
        return {
            "date_created": self.__date_created,
            "date_modified": self.__date_modified,
            "math_ent_list": [math_ent.to_dict() for math_ent in self.math_ent_list],
            "math_ent_seq": self.math_ent_seq,
            "color_dict": self.color_dict,
            "current_math_ent_index": self.current_math_ent_index,
            "integ_start_index": self.integ_start_index,
            "integ_end_index": self.integ_end_index,
            "in_integ_steps": self.in_integ_steps,
            "is_changed": self.is_changed
        }
        
    def from_dict(data):
        color_dict = {int(k): tuple(v) for k, v in data["color_dict"].items()}
        math_ent_list = [MathEntWrapper.from_dict(math_ent) for math_ent in data["math_ent_list"]]
        math_ent_seq = [(i, j) for i, j in data["math_ent_seq"]]
        current_math_ent_index = int(data["current_math_ent_index"])
        
        integ_start_index = int(data["integ_start_index"]) if data["integ_start_index"] is not None else None
        integ_end_index = int(data["integ_end_index"]) if data["integ_end_index"] is not None else None
        in_integ_steps = data["in_integ_steps"]
        is_changed = data["is_changed"]
        
        obj = BoardData(math_ent_list, math_ent_seq, color_dict, data["date_created"], data["date_modified"], current_math_ent_index, integ_start_index, integ_end_index, in_integ_steps, is_changed)
        return obj
    
    def update_date_modified(self):
        self.__date_modified = str(datetime.now())