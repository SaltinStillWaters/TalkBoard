import json
from datetime import date
from .math_ent_wrapper import MathEntWrapper

class BoardData:
    def __init__(self, math_ent_list = [], math_ent_seq = [], color_dict = {}, date_created = str(date.today()), date_modified = str(date.today()), current_math_ent_index = None):
        # math_ent_list contains MathEnt objs
        self.current_math_ent_index = current_math_ent_index
        self.math_ent_list = math_ent_list
        # math_ent_seq contains tuple of index from math_ent_list (i) and index in history (j) - [i, j]
        self.math_ent_seq = math_ent_seq
        # color_dict contains color (RGB) mappings for each math_ent_list index
        self.color_dict = color_dict
        self.__date_created = date_created
        self.__date_modified = date_modified
        
    def get_math_ent_no(self):
        return len(self.math_ent_list)  
    
    def to_dict(self):
        return {
            "date_created": self.__date_created,
            "date_modified": self.__date_modified,
            "math_ent_list": [math_ent.to_dict() for math_ent in self.math_ent_list],
            "math_ent_seq": self.math_ent_seq,
            "color_dict": self.color_dict,
            "current_math_ent_index": self.current_math_ent_index
            }
        
    def from_dict(data):
        color_dict = {int(k): tuple(v) for k, v in data["color_dict"].items()}
        math_ent_list = [MathEntWrapper.from_dict(math_ent) for math_ent in data["math_ent_list"]]
        math_ent_seq = [(i, j) for i, j in data["math_ent_seq"]]
        current_math_ent_index = int(data["current_math_ent_index"])
        obj = BoardData(math_ent_list, math_ent_seq, color_dict, data["date_created"], data["date_modified"], current_math_ent_index)
        return obj
    
    def update_date_modified(self):
        self.__date_modified = str(date.today())