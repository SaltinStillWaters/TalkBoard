import re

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

def get_span(doc, pattern: str):
    matched = re.search(pattern, doc.text, flags=re.IGNORECASE)
    if matched:
        return doc.char_span(matched.start(), matched.end(), alignment_mode="expand")
    return None

# Used to get the target math_ent/eq of a command
def get_target(command_ent, exp_eq_ents, doc):
    command_root = command_ent.root
    next_cmd_token = doc[command_ent.end] if command_ent and command_ent.end < len(doc) else None
    # print('next cmd token:', next_cmd_token)

    respect_span = get_span(doc, r'respect')
    respect_root = respect_span.root if respect_span else None
    next_token = doc[respect_span.end] if respect_span and respect_span.end < len(doc) else None
    
    result = {}
    is_approx = True
    for index, math_ent in enumerate(exp_eq_ents):
        ent_type = math_ent[1]
        
        if respect_root and next_token:
            is_related = (
                next_token in ent_type.ancestors or
                ent_type in next_token.children or
                math_ent[0] == next_token or
                ent_type in next_token.subtree or
                next_token == math_ent[0]
            )
            if is_related:
                # print('is with respect')
                result['respect_index'] = index
                result['respect_type'] = ent_type
                continue
            else:
                # print('>>is with respect')
                pass

        is_related = (
            is_connected(math_ent, command_root) or
            next_cmd_token == math_ent[0]
        )
        # is_related = (
        #     command_root in ent_type.ancestors or
        #     ent_type in command_root.children or
        #     ent_type.head == command_root
        # )

        if is_related and ent_type.dep_ in ['dobj', 'punc']:
            result['target_index'] = index
            result['target_type'] = ent_type
            is_approx = False

        # Fallback: if relation is not clear, use distance
        if is_approx:
            result['target_index'] = index
            result['target_type'] = ent_type

    # Test
    # print("Targets:")
    # for math_ent, dep in zip(target_indices, roles):
    #     print(f"  {math_ent.text} -> {dep}")
    return result

def is_connected(span, command_root):
    for token in span:
        if (
            command_root in token.ancestors or
            token in command_root.ancestors or
            command_root in token.children or
            token in command_root.children or
            token.head == command_root or
            command_root.head == token or
            command_root.dep_
        ):
            return True
    return False