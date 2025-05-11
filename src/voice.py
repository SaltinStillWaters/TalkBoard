# import initializer
# from asr.caller import *

# while True:
#     print('> ')
#     input = asr_caller()
#     print(input)
import spacy 

full = spacy.load('en_core_web_sm')
full.remove_pipe('ner')
full.remove_pipe('lemmatizer')
full.remove_pipe('attribute_ruler')
full.to_disk('dep_parse')
print(full.pipe_names)
nlp = spacy.blank('en')
nlp.tokenizer = full.tokenizer  # optional but helpful
nlp.add_pipe('tagger', source=full)
nlp.add_pipe('parser', source=full)

doc = full("Now get the derivative of < expression > using the chain rule.")
for token in doc:
    print(f"{token.text:<12} {token.dep_:<10} {token.head.text}")