from PyQt5.QtWidgets import QLabel
from PyQt5.QtCore import Qt
import uuid

class EquationLabel(QLabel):
  def __init__(self, text='', parent=None):
        super().__init__(text, parent)
        self.id = str(uuid.uuid4())
        self.setAlignment(Qt.AlignCenter) 
  
  def getId(self):
       return self.id;
    
  def delete_self(self):
        """Delete this label from its parent."""
        if self.parent():
            self.setParent(None)
        self.deleteLater()
