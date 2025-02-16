### Used to genereate patterns to be used in spacy and vosk.
### All functions prefixed with 'generate' will output a list.
### The basic datatype for all output is string,
###     meaning the word 'plus' will be outputted instead of the symbol '+'

from num2words import num2words

def generate_nums():
    """
    Generates a list of numbers in worded format. Modify this function as needed.
    Primarily for generating vosk grammar

    Returns:
        list: List of worded numbers
    """
    result = []
    for i in range(20):
        result.append(num2words(i))
        
    for i in range(20, 100, 10):
        result.append(num2words(i))

    #additional nums
    metric_prefixes = ['hundred', 'thousand', 'million']
    for i in metric_prefixes:
        result.append(i)

    return result


def file_to_dict(input_file, category_delim='\n\n\n', element_delim=' ', category_from_element_delim='\n', encoding='utf-8'):
    """
    Used if you have a text file that contain groups of words. See spacy_patterns.txt for a sample.

    Args:
        input_file (str): File to extract from
        category_delim (str, optional): Seperator between categories. 
                                        Defaults to '\n\n\n'.
        element_delim (str, optional):  Seperator between elements. 
                                        Defaults to ' '.
        category_from_element_delim (str, optional): Seperator between category 
                                        and elements. Defaults to '\n'.
        encoding (str, optional):       Character encoding of text file. 
                                        Defaults to 'utf-8'.
        
    Returns:
        dict: Dictionary of all groups of elements.
    """
    with open(input_file, 'r', encoding=encoding) as f:
        file = f.read().strip()
        categories = file.split(category_delim)
        
        result = {}
        
        for category in categories:
            category_name, elements = category.split(category_from_element_delim)
            result[category_name] = elements.split(element_delim)
        
        return result

def file_to_list(input_file, delimmiter=' '):
    """
    Used if you have a text file that contain a single group of words.

    Args:
        input_file (str): File to extract from
        delimmiter (str, optional): Seperator for each element. Defaults to ' '.

    Returns:
        list: Elements in the file.
    """
    with open(input_file, 'r', encoding='utf-8') as f:
        result = f.read().strip().split(delimmiter) 
        return result
    

def to_json_string(lists=[[]], dicts=[[]], final_element='[unk]'):
    """
    Takes in a list of: lists and/or dicts and outputs them as a json string.
    The output can be used as direct input for the grammar of vosk. 

    Args:
        lists (list, optional): A list of lists. Enclose the list with '[]',
                                if you only have 1 list. Defaults to [[]].
        dicts (list, optional): A list of dicts. Enclose the dict with '[]',
                                if you only have 1 dicts. Defaults to [[]].
        final_element (str, optional): Additional element to be added. 
                                Acts as the placeholder of all unkown words 
                                in the context of vosk. Defaults to '[unk]'.

    Returns:
        str: _description_
    """
    result = '['
    
    for list in lists:
        for element in list:
            result += f'"{element}", '
    for dict in dicts:
        for values in dict.values():
            for value in values:
                result += f'"{value}", '
    
    result += f'"{final_element}"]'
    
    return result


# Example use case
# specify where to write
def generate_patterns(output_grammar_file, input_spacy_file):
    """
    Generates grammar for vosk using a spacy entities file

    Args:
        output_grammar_file (str): output file to write the grammar to
        input_spacy_file (str): input file where spacy entities are defined. 
        Must follow specific format
    """
    with open(output_grammar_file, 'w', encoding='utf-8') as f:
        f.write(to_json_string(dicts=[file_to_dict(input_spacy_file)]))