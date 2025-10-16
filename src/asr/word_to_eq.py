from word2number import w2n
import re

# Math detection patterns - Enhanced to better capture nested functions
pattern_expr = r'(^|\s)(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt|cbrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt|cbrt|pi|x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*)((\+|\-|(\*\*)|\*|/|\^)(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt|cbrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt|cbrt|pi|x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*))*($|\s)'

pattern_eq = r'(^|\s)(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt|cbrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt|cbrt|pi|x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*)((\+|\-|(\*\*)|\*|/|\^)(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt|cbrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt|cbrt|pi|x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*))*\=(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt|cbrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt|cbrt|pi|x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*)((\+|\-|(\*\*)|\*|/|\^)(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt|cbrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt|cbrt|pi|x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*))*($|\s)'

# Word to number mappings
supported_nums = {
    'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4,
    'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9,
    'ten': 10, 'eleven': 11, 'twelve': 12, 'thirteen': 13,
    'fourteen': 14, 'fifteen': 15, 'sixteen': 16, 'seventeen': 17,
    'eighteen': 18, 'nineteen': 19, 'twenty': 20, 'thirty': 30,
    'forty': 40, 'fifty': 50, 'sixty': 60, 'seventy': 70,
    'eighty': 80, 'ninety': 90, 'hundred': 100, 'thousand': 1000,
    'and' : 0
}

# Single digit words
single_digits = {'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'}

# Enhanced function phrases with more variations
function_phrases = {
    "by" : "pi",
    "pie" : "pi", 
    "it pi" : "it by", 
    "it pie" : "it by", 
    "this pi" : "this by", 
    "this pie" : "this by", 
    "side pi" : "side by", 
    "side pie" : "side by", 
    "expression pi" : "expression by", 
    "expression pie" : "expression by", 
    "equation pi" : "equation by", 
    "equation pie" : "equation by", 
    "two it" : "to it",
    "natural logarithm of": "ln ",
    "natural log of": "ln ",
    "logarithm of": "log ",
    "log of": "log ",
    "log": "log ",
    "co sine of": "cos ",
    "co sine": "cos ",
    "cosine of": "cos ",
    "cosine": "cos ",
    "cos": "cos ",
    "co tangent of": "cot ",
    "co tangent": "cot ",
    "co tan of": "cot ",
    "co tan": "cot ",
    "cot": "cot ",
    "co secant of": "csc ",
    "co second of": "csc ",
    "co secant": "csc ",
    "co second": "csc ",
    "co sec of": "csc ",
    "co sec": "csc ",
    "sine of": "sin ",
    "sine": "sin ",
    "tangent of": "tan ",
    "tangent": "tan ",
    "tan of": "tan ",
    "tan": "tan ",
    "secant of": "sec ",
    "secant": "sec ",
    "sec of": "sec ",
    "sec": "sec ",
    "exponential of": "exp ",
    "e two the": "exp ",
    "e raised two": "exp ",
    "e raised": "exp ",
    "cube root of": "cbrt ",
    "cube root": "cbrt ",
    "square root of": "sqrt ",
    "square root": "sqrt ",
    "squared": "^2 ",
    "square": "^2 ",
    "cubed": "^3 ",
    "cube": "^3 ",
    "point": ".",
    "negative": "-",
    "switch two": 'switch to',
    "two both": "to both",
    "two the left": "to the left",
    "two the right": "to the right",
    "two left": "to left",
    "two right": "to right",
    "with respect two": "with respect to",
    "respect two": "respect to",
    "respect": "respect to",
    "respect to to": "respect to",
    
    "raise two the first power": "^1",
    "raise two first power": "^1",
    "raise two the second power": "^2",
    "raise two second power": "^2",
    "raise two the third power": "^3",
    "raise two third power": "^3",
    "raise two the fourth power": "^4",
    "raise two fourth power": "^4",
    "raise two the fifth power": "^5",
    "raise two fifth power": "^5",
    "raise two the sixth power": "^6",
    "raise two sixth power": "^6",
    "raise two the seventh power": "^7",
    "raise two seventh power": "^7",
    "raise two the eighth power": "^8",
    "raise two eighth power": "^8",
    "raise two the ninth power": "^9",
    "raise two ninth power": "^9",
    "raise two the tenth power": "^10",
    "raise two tenth power": "^10",

    
    "a half": "1/2",
    "half": "/2",
    "halves": "/2",
    "a third": "1/3",
    "third": "/3",
    "thirds": "/3",
    "a fourth": "1/4",
    "fourth": "/4",
    "fourths": "/4",
    "a fifth": "1/5",
    "fifth": "/5",
    "fifths": "/5",
    "a sixth": "1/6",
    "sixth": "/6",
    "sixths": "/6",
    "a seventh": "1/7",
    "seventh": "/7",
    "sevenths": "/7",
    "an eighth": "1/8",
    "a eighth": "1/8",
    "eighth": "/8",
    "eighths": "/8",
    "a ninth": "1/9",
    "ninth": "/9",
    "ninths": "/9",
    "a tenth": "1/10",
    "tenth": "/10",
    "tenths": "/10",
}

# Operator to symbol mappings
operator_to_symbol = {
    'open': '(',
    'close': ')',
    'plus': '+',
    'minus': '-',
    'times': '*',
    'multiplied pi': '*',
    'multiplied': '*',
    'divided pi' : '/',
    'divided': '/',
    'all over': ')/(',
    'over': '/',
    'is equals': '=',
    'is equal': '=',
    'equals': '=',
    'equal': '=',
    'raised the': '^',
    'raise the': '^',
    'raised two the power of': '^',
    'raise two the power of': '^',
    'raise two power': '^',
    'raise two power': '^',
    'raised two the': '^',
    'raise two the': '^',
    'raised two': '^',
    'raise two': '^',
    'raised': '^',
    'raise': '^',
}

def result_catcher(raw_input):
    """
    Catch the result of the caller to convert keywords to their respective math vals and tag equations and expressions.
    """
    text = raw_input.strip().lower()
    print('\n\n', '=' * 50)
    print('RAW INPUT:', text)
    
    for phrase, func in function_phrases.items():
        text = re.sub(r'(^|\s+)' + re.escape(phrase) + r'($|\s+)', ' ' + func + ' ', text)

    for phrase, symbol in operator_to_symbol.items():   
        text = re.sub(r'(^|\s+)' + re.escape(phrase) + r'($|\s+)', ' ' + symbol + ' ', text)
    
    processed_input = text

    result = ''
    number_sequence = ''
    
    words = processed_input.split()
    i = 0
    while i < len(words):
        just_added = False
        word = words[i]

        # Build up number sequences from supported number words or digits or '.' for decimal
        if word in supported_nums:
            number_sequence += ' ' + word

        # Lookahead to next word if any
        next_word = words[i+1] if i+1 < len(words) else None

        # If number_sequence exists and next word is NOT a variable or number word, flush it
        if number_sequence and (not next_word or next_word not in supported_nums):
            parsed_num = parse_number(number_sequence)
            result += ' ' + parsed_num
            number_sequence = ''
            just_added = True
        
        if not number_sequence and not just_added:
            result += ' ' + word
        i += 1

    # If any number is left unprocessed
    if number_sequence:
        parsed_num = parse_number(number_sequence)
        result += ' ' + parsed_num

    
    result = re.sub(r'\s*\.\s*', '.', result.strip())

    tagged_sentence, entities = tag_math_entities(result)

    tagged_sentence = re.sub(r'/2', ' have ', tagged_sentence)
    tagged_sentence = re.sub(r'/', ' divide it ', tagged_sentence)
    tagged_sentence = re.sub(r'\s+', ' ', tagged_sentence)

    print('\nPROCESSED:', tagged_sentence)
    return {
        'sentence': tagged_sentence,
        'entities': entities
    }
    
def tag_math_entities(text):
    """
    Identifies and tags mathematical expressions and equations in text.
    Returns both the tagged text and a list of identified entities.
    """
    entities = []
    
    result = ''
    last_index = 0
    # Parentheses completion
    for match in re.finditer(pattern_expr, text):
        start, end = match.start(), match.end()
        temp = match.group()
        stack = []
        unmatched_closing = 0
        
        for char in temp:
            if char == '(':
                stack.append(char)
            elif char == ')':
                if stack:
                    stack.pop()
                else:
                    unmatched_closing += 1
        
        fixed_temp = ' (' * unmatched_closing + temp + ')' * len(stack)
        result += text[last_index:start] + fixed_temp
        last_index = end
    result += text[last_index:]
    
    text = result
    print('\nPARENTHESIS FIXED:', text)

    # Find equations first (to differentiate them from expressions)
    for match in re.finditer(pattern_eq, text):
        entities.append({'text': match.group().strip(), 'type': 'equation'})
    
    for entity in entities:
        if entity['type'] == 'equation':
            text = text.replace(entity['text'], ' <equation> ')

    # Find expressions (exclude those already detected as equations)
    for match in re.finditer(pattern_expr, text):
        if match.group().strip() == 'pi':
            continue
        entities.append({'text': match.group().strip(), 'type': 'expression'})
    
    for entity in entities:
        if entity['type'] == 'expression':
            text = text.replace(entity['text'], ' <expression> ')
    # tagged = re.sub(pattern_expr, ' <expression> ', text)
    tagged = re.sub(r'(^|\s)pi(\s|$)', ' by ', text)

    return tagged.strip(), entities

# Check if a sequence contains only single-digit numbers
def is_single_digit_sequence(seq):
    words = seq.strip().split()
    return all(word in single_digits for word in words)

# Parse a sequence of number words into a numeric string
def parse_number(seq):
    try:
        seq = seq.strip()
        if is_single_digit_sequence(seq):
            return ''.join(str(supported_nums[w]) for w in seq.split())
        return str(w2n.word_to_num(seq))
    except Exception as e:
        print(f"[WARN] Could not parse number sequence: '{seq}'")
        return seq

# Test 
# directly run word_to_eq.py
def test():
    test_cases = [
        "we have the two natural logarithm of x",
        "the sine of x plus cosine of y equals one",
        "natural logarithm of x squared plus five",
        "we need to calculate the square root of sixteen",
        "logarithm of three x squared",
        "natural logarithm of x plus five y",
        "cosine of square root of twenty five",
        "sine of x plus logarithm of y minus five",
        "tangent of cosine of sine of x",
        "x raised two the power of two",
        "x raised two three point 5",
        "I have open two hundred fifty dollars"
    ]
    
    for test in test_cases:
        result = result_catcher(test)
        print(f"\nInput: {test}")
        print(f"Output sentence: {result['sentence']}")
        print(f"Entities: {result['entities']}")
        

if __name__ == "__main__":
    test()