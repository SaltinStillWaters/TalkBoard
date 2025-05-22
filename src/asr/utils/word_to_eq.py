from word2number import w2n
import re

# Math detection patterns - Enhanced to better capture nested functions
pattern_expr = r'(^|\s)(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*)((\+|\-|(\*\*)|\*|\/|\^)(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*))*($|\s)'

pattern_eq = r'(^|\s)(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*)((\+|\-|(\*\*)|\*|\/|\^)(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*))*\=(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*)((\+|\-|(\*\*)|\*|\/|\^)(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*))*($|\s)'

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
    "natural logarithm of": "ln ",
    "natural log of": "ln ",
    "logarithm of": "log ",
    "log of": "log ",
    "log": "log ",
    "cosine of": "cos ",
    "cos": "cos ",
    "cotangent of": "cot ",
    "cot": "cot ",
    "cotan": "cot ",
    "cotan of": "cot ",
    "cosecant of": "csc ",
    "cosec": "csc ",
    "cosec of": "csc ",
    "sine of": "sin ",
    "sine": "sin ",
    "tangent of": "tan ",
    "tan of": "tan ",
    "secant of": "sec ",
    "sec of": "sec ",
    "exponential of": "exp ",
    "e two the": "exp ",
    "square root of": "sqrt ",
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
    
    "two the first": "to the firsts",
    "two the first": "to the first",
    "two first": "to firsts",
    "two first": "to first",
    "two the second": "to the seconds",
    "two the second": "to the second",
    "two second": "to seconds",
    "two second": "to second",
    "two the third": "to the thirds",
    "two the third": "to the third",
    "two third": "to thirds",
    "two third": "to third",
    "two the fourth": "to the fourths",
    "two the fourth": "to the fourth",
    "two fourth": "to fourths",
    "two fourth": "to fourth",
    "two the fifth": "to the fifths",
    "two the fifth": "to the fifth",
    "two fifth": "to fifths",
    "two fifth": "to fifth",
    "two the sixth": "to the sixths",
    "two the sixth": "to the sixth",
    "two sixth": "to sixths",
    "two sixth": "to sixth",
    "two the seventh": "to the sevenths",
    "two the seventh": "to the seventh",
    "two seventh": "to sevenths",
    "two seventh": "to seventh",
    "two the eighth": "to the eighths",
    "two the eighth": "to the eighth",
    "two eighth": "to eighths",
    "two eighth": "to eighth",
    "two the ninth": "to the ninths",
    "two the ninth": "to the ninth",
    "two ninth": "to ninths",
    "two ninth": "to ninth",
    "two the tenths": "to the tenthss",
    "two the tenths": "to the tenths",
    "two tenths": "to tenthss",
    "two tenths": "to tenths",
    
    "raised two the first": "raised to the firsts",
    "raised two the first": "raised to the first",
    "raised two first": "raised to firsts",
    "raised two first": "raised to first",
    "raised two the second": "raised to the seconds",
    "raised two the second": "raised to the second",
    "raised two second": "raised to seconds",
    "raised two second": "raised to second",
    "raised two the third": "raised to the thirds",
    "raised two the third": "raised to the third",
    "raised two third": "raised to thirds",
    "raised two third": "raised to third",
    "raised two the fourth": "raised to the fourths",
    "raised two the fourth": "raised to the fourth",
    "raised two fourth": "raised to fourths",
    "raised two fourth": "raised to fourth",
    "raised two the fifth": "raised to the fifths",
    "raised two the fifth": "raised to the fifth",
    "raised two fifth": "raised to fifths",
    "raised two fifth": "raised to fifth",
    "raised two the sixth": "raised to the sixths",
    "raised two the sixth": "raised to the sixth",
    "raised two sixth": "raised to sixths",
    "raised two sixth": "raised to sixth",
    "raised two the seventh": "raised to the sevenths",
    "raised two the seventh": "raised to the seventh",
    "raised two seventh": "raised to sevenths",
    "raised two seventh": "raised to seventh",
    "raised two the eighth": "raised to the eighths",
    "raised two the eighth": "raised to the eighth",
    "raised two eighth": "raised to eighths",
    "raised two eighth": "raised to eighth",
    "raised two the ninth": "raised to the ninths",
    "raised two the ninth": "raised to the ninth",
    "raised two ninth": "raised to ninths",
    "raised two ninth": "raised to ninth",
    "raised two the tenths": "raised to the tenthss",
    "raised two the tenths": "raised to the tenths",
    "raised two tenths": "raised to tenthss",
    "raised two tenths": "raised to tenths",
    
    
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
    'multiplied by': '*',
    'multiplied': '*',
    'divided by' : '/',
    'divided': '/',
    'over': '/',
    'equals': '=',
    'equal': '=',
    'raised two the power of': '^',
    'raise two the power of': '^',
    'raised two the': '^',
    'raise two the': '^',
    'raised two': '^',
    'raise two': '^',
}

def result_catcher(raw_input):
    """
    Catch the result of the caller to convert keywords to their respective math vals and tag equations and expressions.
    """
    text = raw_input.strip().lower()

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

    # Find equations first (to differentiate them from expressions)
    for match in re.finditer(pattern_eq, text):
        entities.append({'text': match.group().strip(), 'type': 'equation'})
    
    text = re.sub(pattern_eq, ' <equation> ', text)

    # Find expressions (exclude those already detected as equations)
    for match in re.finditer(pattern_expr, text):
        entities.append({'text': match.group().strip(), 'type': 'expression'})

    # Replace equations and expressions with tags
    tagged = re.sub(pattern_expr, ' <expression> ', text)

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