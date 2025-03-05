import json

class BoardData:
    def __init__(self, math_ent_list = [], math_ent_seq = []):
        # math_ent_list contains MathEnt objs
        self.math_ent_list = math_ent_list
        # math_ent_seq contains tuple of index from math_ent_list (i) and index in history (j) - [i, j]
        self.math_ent_seq = math_ent_seq
        
    def get_math_ent_no(self):
        return len(self.math_ent_list)  
    
    def to_dict(self):
        return {
            "math_ent_list": [math_ent.to_dict() for math_ent in self.math_ent_list],
            "math_ent_seq": self.math_ent_seq
            }
        
    def from_dict(data):
        obj = BoardData(data["math_ent_list"], data["math_ent_seq"])
        return obj