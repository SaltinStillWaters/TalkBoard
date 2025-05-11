import re

text = "okay hello this is sin(cos(x**2+3)) and this is an equation: x+2=y-3"

pattern_expr = r'(^|\s)(\+|\-)*((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)\()*\(*(\+|-)*(x|y|z|m|n|\d)\)*((\+|\-|(\*\*)|\*|\/)(\+|\-)*((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)\()*\(*(\+|-)*(x|y|z|m|n|\d)\)*)*($|\s)'

pattern_eq = r'(^|\s)(\+|\-)*((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)\()*\(*(\+|-)*(x|y|z|m|n|\d)\)*((\+|\-|(\*\*)|\*|\/)(\+|\-)*((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)\()*\(*(\+|-)*(x|y|z|m|n|\d)\)*)*\=(\+|\-)*((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)\()*\(*(\+|-)*(x|y|z|m|n|\d)\)*((\+|\-|(\*\*)|\*|\/)(\+|\-)*((sin|cos|tan|csc|sec|cot|exp|log|ln|sqrt)\()*\(*(\+|-)*(x|y|z|m|n|\d)\)*)*($|\s)'

math_ent_str_list = []

matches = re.finditer(pattern_expr, text)
for match in matches:
    math_ent_str_list.append(match.group())
    
matches = re.finditer(pattern_eq, text)
for match in matches:
    math_ent_str_list.append(match.group())
    
print(math_ent_str_list)

pre_processed = re.sub(pattern_expr, ' <EXPRESSION> ', text)
pre_processed = re.sub(pattern_eq, ' <EQUATION> ', pre_processed)
print(pre_processed)
