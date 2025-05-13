from .get_command import *

prep2direction = {
    'to': 'dest',
    'into': 'dest',
    'onto': 'dest',
    'from': 'source',
    'out': 'source',
    'of': 'source',
}

def get_attributes(command_ent, attr_ents):
    command_root = command_ent.root
    attributes = []

    for attr in attr_ents:
        attr_root = attr.root
        direction = None
        role = None

        # Check if related to the command
        is_related = (
            command_root in attr_root.ancestors or
            attr_root in command_root.children or
            attr_root.head == command_root
        ) or abs(attr_root.i - command_root.i) <= 5

        if not is_related:
            continue

        # Look for prepositional modifier ("to", "from", etc.)
        for token in attr_root.lefts:
            if token.dep_ == 'case' and token.pos_ == 'ADP':
                direction = token.text.lower()
                break
        
        # Fallback: sometimes the 'case' is under the head of the pobj
        if direction is None and attr_root.dep_ == 'pobj':
            for token in attr_root.head.children:
                if token.dep_ == 'case' and token.pos_ == 'ADP':
                    direction = token.text.lower()
                    break

        # Assign a general syntactic role
        if attr_root.dep_ in {'obl', 'nmod', 'pobj', 'advmod'}:
            role = attr_root.dep_
        else:
            role = 'proximity'

        attributes.append({
            'text': attr.text,
            'direction': prep2direction.get(direction),
            # 'dep': role,
            # 'span': attr
        })

    result = []
    for attr in attributes:
        if not attr['direction']:
            if 'right' in attr['text']:
                result.append('to_right')
            else:
                result.append('to_left')
                
        if attr['direction'] == 'source':
            if 'right' in attr['text']:
                result.append('to_left')
            else:
                result.append('to_right')
                
            
    ## Debug output
    # print("Command Attributes with Direction:")
    # for attr in attributes:
    #     print(f"  {attr['text']} ({attr['direction']})")

    return result

def get_target(command_ent, exp_eq_ents):
    command_root = command_ent.root
    target_indices = []
    target_types = []
    roles = []

    for index, expr in enumerate(exp_eq_ents):
        expr_root = expr.root
        likely_roles = {'dobj', 'pobj', 'attr', 'nmod', 'conj', 'obl'}

        is_related = (
            command_root in expr_root.ancestors or
            expr_root in command_root.children or
            expr_root.head == command_root
        )

        if is_related and expr_root.dep_ in likely_roles:
            target_indices.append(index)
            target_types.append(expr.text[1:-1])
            roles.append(expr_root.dep_)

        # Fallback: if relation is not clear, use distance
        elif is_related or abs(expr_root.i - command_root.i) <= 5:
            target_indices.append(index)
            target_types.append(expr.text[1:-1])
            roles.append('proximity')

    # Test
    # print("Targets:")
    # for expr, dep in zip(target_indices, roles):
    #     print(f"  {expr.text} -> {dep}")
    
    return target_indices, target_types