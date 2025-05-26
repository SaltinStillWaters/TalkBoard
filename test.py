

import re

def find_and_replace(text, pattern, replacement):
    """
    Finds all matches of the regex pattern in the text and replaces them with the replacement.

    Parameters:
        text (str): The input string to search in.
        pattern (str): The regex pattern to find.
        replacement (str): The string to replace matches with.

    Returns:
        str: The modified string with replacements.
    """
    try:
        result = re.sub(pattern, replacement, text)
        return result
    except re.error as e:
        return f"Regex error: {e}"

# Example usage
if __name__ == "__main__":
    text = " divide it 8"
    pattern_expr = r'(^|\s)(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*)((\+|\-|(\*\*)|\*|\/|\^)(((\(|\)|\s)*)(\+|\-)*((\(|\)|\s)*)((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)((\(|\)|\s)*))*((\(|\)|\s)*)(\+|-)*((\(|\)|\s)*)(x|y|z|m|n|(\d(\.(\d)*)?)))+((\(|\)|\s)*))*($|\s)'
    
    new_text = find_and_replace(text, pattern_expr, '<EXPRESSION>')
    print("Modified text:", new_text)