import spacy
from spacy import displacy

nlp = spacy.load("en_core_web_sm")  # or your custom model
doc = nlp("let <equation>.")

displacy.render(doc, style="ent", jupyter=True)
