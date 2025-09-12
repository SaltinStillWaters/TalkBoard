import spacy
from spacy import displacy

nlp = spacy.load("en_core_web_sm")  # or your custom model
doc = nlp("let <equation>.")

displacy.render(doc, style="ent", jupyter=True)
html = displacy.render(doc, style="ent", page=True)  # page=True adds full HTML structure

# Save to an HTML file
with open("entities.html", "w", encoding="utf-8") as f:
    f.write(html)

html = displacy.render(doc, style="dep", page=True)  # page=True adds full HTML structure

# Save to an HTML file
with open("dep.html", "w", encoding="utf-8") as f:
    f.write(html)
