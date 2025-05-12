from .get_command import *

def get_target(command_ent, exp_eq_ents):
    print(exp_eq_ents)
    command_root = command_ent.root
    target_indices = []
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
            target_indices.append(expr)
            roles.append(expr_root.dep_)

        # Fallback: if relation is not clear, use distance
        elif is_related or abs(expr_root.i - command_root.i) <= 3:
            target_indices.append(index)
            roles.append('proximity')

    ## Test
    # print("Targets:")
    # for expr, dep in zip(target_indices, roles):
    #     print(f"  {expr.text} -> {dep}")

    return target_indices