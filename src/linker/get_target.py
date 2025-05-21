_prep2direction = {
    'to': 'dest',
    'into': 'dest',
    'onto': 'dest',
    'from': 'source',
    'out': 'source',
    'of': 'source',
}

def get_direction(command_ent, attr_ents):
    # print('\n', command_ent, '\n')
    if not command_ent:
        return None
    
    if isinstance(command_ent, str):
        first_attr = attr_ents[0].text
        if 'right' in first_attr:
            return 'to_right'
        elif 'left' in first_attr:
            return 'to_left'
        else:
            return 'both'
            
    command_root = command_ent.root
    proximity_matches = []
    
    for attr in attr_ents:
        attr_root = attr.root
        direction = None
        # role = None

        # Check if related to the command
        if (
                command_root in attr_root.ancestors or
                attr_root in command_root.children or
                attr_root.head == command_root
        ):
            confidence = 2
        elif abs(attr_root.i - command_root.i) <= 20:
            confidence = 1
        else:
            continue

        # Looks for prepositional modifier ("to", "from", etc.)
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

        ## Assign a general syntactic role. Optional
        # if attr_root.dep_ in {'obl', 'nmod', 'pobj', 'advmod'}:
        #     role = attr_root.dep_
        # else:
        #     role = 'proximity'

        if 'right' not in attr.text and 'left' not in attr.text:
            return 'both'
            
        # For tranpose
        direction = _prep2direction.get(direction, None)
        result = None
        match direction:
            case 'source':
                if 'right' in attr.text:
                    result = 'to_left'
                elif 'left' in attr.text:
                    result = 'to_right'
            case 'dest' | None:
                if 'right' in attr.text:
                    result = 'to_right'
                elif 'left' in attr.text:
                    result = 'to_left'
                
        if confidence == 1:
            proximity_matches.append(result)
        else:
            return result
    
    if len(proximity_matches) > 0:
        return proximity_matches[0]
    return None
                
    ## Debug output
    # print("Command Attributes with Direction:")
    # for attr in attributes:
    #     print(f"  {attr['text']} ({attr['direction']})")


# Used to get the target expr/eq of a command
def get_target(command_ent, exp_eq_ents):
    # print(command_ent, type(command_ent))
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
        elif is_related or abs(expr_root.i - command_root.i) <= 20:
            target_indices.append(index)
            target_types.append(expr.text[1:-1])
            roles.append('proximity')

    # Test
    # print("Targets:")
    # for expr, dep in zip(target_indices, roles):
    #     print(f"  {expr.text} -> {dep}")
    return target_indices, target_types