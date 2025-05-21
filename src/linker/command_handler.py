import traceback

class CommandStateManager:
    _state_by_board = {}

    @classmethod
    def _ensure_board(cls, board):
        if board not in cls._state_by_board:
            cls._state_by_board[board] = {
                'equation_tracker': -1,
                'equation_count': 0,
                'allow_sympy_except': False
            }
    
    @classmethod
    def _ensure_key(cls, board, key):
        if key not in cls._state_by_board[board]:
            raise Exception(f'Error, invalid key: {key}. Only accepts: equation_tracker, equation_count, allow_sympy_except')
        
    @classmethod
    def get(cls, board, key):
        cls._ensure_board(board)
        cls._ensure_key(board, key)
        return cls._state_by_board[board][key]

    @classmethod
    def set(cls, board, key, val):
        cls._ensure_board(board)
        cls._ensure_key(board, key)
        cls._state_by_board[board][key] = val
    
    @classmethod
    def inc(cls, board, key):
        cls._ensure_board(board)
        cls._ensure_key(board, key)

        val = cls._state_by_board[board][key]
        if isinstance(val, int) and not isinstance(val, bool):
            cls._state_by_board[board][key] += 1
        else:
            raise Exception(f'Error: can only increment ints. Cannot do so for key: {key} with type: {type(val)}')

    @classmethod
    def display(cls, board):
        print('='*20)
        print(cls._state_by_board[board])
    
_CSM = CommandStateManager

class CommandContext:
    def __init__(self, board, command, audio_text: str, targets, target_types: list, packed_ents: list, exp_eq_list: list, direction: str | None):
        self.board = board
        self.command = command
        self.audio_text = audio_text
        self.targets = targets
        self.target_types = target_types
        self.packed_ents = packed_ents
        self.exp_eq_list = exp_eq_list
        self.direction = direction
        
def handle_0_ctx(ctx: CommandContext):
    ctx.board.modify_math_ent([ctx.command['text']], _CSM.get(ctx.board, 'equation_tracker'))

def handle_switch(ctx: CommandContext):
    math_expr = next((x['text'] for x in ctx.exp_eq_list if x['type'] == 'expression'), None)
    
    try:
        new_track = int(math_expr)
        if new_track >= _CSM.get(ctx.board, 'equation_count'):
            raise Exception('No equation exists')
        _CSM.set(ctx.board, 'equation_tracker', new_track)
    except Exception as ex:
        print(ex)
                
def handle_1_expr(ctx: CommandContext):
    try:
        direction = ctx.command.get('direction')
        if 'left' in direction:
            direction = 'lhs'
        elif 'right' in direction:
            direction = 'rhs'
        else:
            direction = None
    except Exception as e:
        print('got exception', e)
        traceback.print_exc()
        direction = None
        
    if ctx.targets:  # check that there's at least 1 target 
        ctx.board.modify_math_ent([ctx.command['text'], ctx.targets[0], direction], _CSM.get(ctx.board, 'equation_tracker'))
    else:
        print(f'[{ctx.command["text"]} failed. Missing 1 target expression]')

def handle_setup(ctx: CommandContext):
    targets, target_types = get_args_setup(ctx.targets, ctx.target_types, ctx.exp_eq_list)
    
    #removes '_setup' so command['text'] can be used directly for modify_math_ent 
    print('command_text', ctx.command['text'])
    ctx.command['text'] = ctx.command['text'].removeprefix('setup').removeprefix('_') 
    print('command_text', ctx.command['text'])
    print('TARGETS:', targets, target_types)
    eq = get_first_eq(targets, target_types)
    expr = get_first_expr(targets, target_types)
    print('eq:', eq, 'exp:', expr)
    if eq:
        ctx.board.add_math_ent(eq)
        _CSM.set(ctx.board, 'equation_tracker', _CSM.get(ctx.board, 'equation_count'))
        _CSM.inc(ctx.board, 'equation_count')
        _CSM.display(ctx.board)
    else:
        print('Can be Ignored. CANNOT DO. EXPECTS AN EQ, GOT AN EXPR')
    _CSM.display(ctx.board)

    if ctx.command['text']: # if ctx.command['text'] is not blank, then it is for integ/deriv
        if eq:
            if expr:
                ctx.board.modify_math_ent([ctx.command['text'], expr], _CSM.get(ctx.board, 'equation_tracker'))
            else:
                ctx.board.modify_math_ent([ctx.command['text']], _CSM.get(ctx.board, 'equation_tracker'))            
        else:
            if ctx.command['text'] == 'differentiate':
                handle_differentiate(ctx)
            elif ctx.command['text'] == 'integrate':
                handle_integrate(ctx)


def handle_differentiate(ctx: CommandContext):
    _CSM.set(ctx.board, 'allow_sympy_except', True)
    expr = get_first_expr(ctx.targets, ctx.target_types)
    if expr:
        print('done diff/integ with expr')
        ctx.board.modify_math_ent([ctx.command['text'], expr], _CSM.get(ctx.board, 'equation_tracker'))
    else:
        print('done diff/integ without expr')
        ctx.board.modify_math_ent([ctx.command['text']], _CSM.get(ctx.board, 'equation_tracker'))
    
    if not _CSM.get(ctx.board, 'allow_sympy_except'):
        print('done exec diff/integ expr')
        ctx.command['text'] = 'execute_' + ctx.command['text']
        ctx.board.modify_math_ent([ctx.command['text']], _CSM.get(ctx.board, 'equation_tracker'))
    _CSM.set(ctx.board, 'allow_sympy_except', False)

def handle_integrate(ctx: CommandContext):
    _CSM.set(ctx.board, 'allow_sympy_except', True)
    expr = get_first_expr(ctx.targets, ctx.target_types)
    if expr:
        ctx.board.modify_math_ent([ctx.command['text'], expr], _CSM.get(ctx.board, 'equation_tracker'))
    else:
        ctx.board.modify_math_ent([ctx.command['text']], _CSM.get(ctx.board, 'equation_tracker'))
    
    if not _CSM.get(ctx.board, 'allow_sympy_except'):
        ctx.command['text'] = 'all_integration_steps'
        ctx.board.modify_math_ent([ctx.command['text']], _CSM.get(ctx.board, 'equation_tracker'))
    _CSM.set(ctx.board, 'allow_sympy_except', False)
    
    # _CSM.set(ctx.board, 'allow_sympy_except', True)
    # ctx.board.modify_math_ent([ctx.command['text']], _CSM.get(ctx.board, 'equation_tracker'))
    
    # _CSM.set(ctx.board, 'allow_sympy_except', False)
    # ctx.command['text'] = 'execute_' + ctx.command['text']
    # ctx.board.modify_math_ent([ctx.command['text']],  _CSM.get(ctx.board, 'equation_tracker'))

def handle_graph(ctx: CommandContext):
    ctx.board.add_graph(_CSM.get(ctx.board, 'equation_tracker'))

def handle_transpose(ctx: CommandContext):
    if not ctx.direction:
        ctx.direction = '' # so that it defaults when modify_math_ent() is called
        
    expr = get_first_expr(ctx.targets, ctx.target_types)

    # falls back to '_term' if expr is present
    # can be changed if you think '_all' takes precedence
    ctx.command['text'] = 'transpose_term' if expr else ctx.command['text']
    if ctx.command['text'] == 'transpose_term':
        if expr:
            ctx.board.modify_math_ent([ctx.command['text'], expr], _CSM.get(ctx.board, 'equation_tracker'))
        else:
            print('Missing expression to transpose')
    elif ctx.command['text'] == 'transpose_all':
        ctx.board.modify_math_ent([ctx.command['text'], ctx.direction],  _CSM.get(ctx.board, 'equation_tracker'))

# Absolutely no other args except the command
def handle_no_args(ctx: CommandContext):
    ctx.board.modify_math_ent([ctx.command['text']])

    
COMMAND_HANDLERS = {
    'switch': handle_switch,

    'next_integration_step': handle_no_args,
    'all_integration_steps': handle_no_args,
    
    'undo': handle_no_args,
    'redo': handle_no_args,
    
    'differentiate': handle_differentiate,

    'integrate': handle_integrate,

    'graph': handle_graph,
    
    'setup': handle_setup,
    'setup_integrate': handle_setup,
    'setup_differentiate': handle_setup,
    
    'square': handle_0_ctx,
    'cube': handle_0_ctx,
    'squareroot': handle_0_ctx,
    'cuberoot': handle_0_ctx,
    'product_rule': handle_0_ctx,
    'quotient_rule': handle_0_ctx,
    'power_rule': handle_0_ctx,
    'chain_rule': handle_0_ctx,
    'simplify': handle_0_ctx,
    
    'execute_differentiation': handle_0_ctx,
    'execute_integration': handle_0_ctx,
    
    'integrate_with_steps': handle_0_ctx,
        
    'add': handle_1_expr,
    'sub': handle_1_expr,
    'mult': handle_1_expr,
    'div': handle_1_expr,
    'raise_to': handle_1_expr,
    'factor_out': handle_1_expr,
    
    'transpose_term': handle_transpose,
    'transpose_all': handle_transpose,
}

def get_first_eq(targets: list[str], target_types: list[str]):
    for x, type in enumerate(target_types):
        if type == 'equation':
            return targets[x]
    return None

def get_first_expr(targets: list[str], target_types: list[str]):
    for x, type in enumerate(target_types):
        if type == 'expression':
            return targets[x]
    return None

def get_args_setup(targets: list[str], target_types: list[str], exp_eq_list):
    # Prevents mutation of args
    targets = targets.copy()
    target_types = target_types.copy()
    
    math_expr = next((x['text'] for x in exp_eq_list if x['type'] == 'expression'), None)
    if math_expr:
        # we only want a term here
        math_expr = math_expr if len(math_expr) == 1 else None
    
    math_eq = next((x['text'] for x in exp_eq_list if x['type'] == 'equation'), None)

    # supplies eq and exp if get_targets didnt yield results
    if len(targets) == 0:
        if math_expr:
            targets.append(math_expr)
            target_types.append('expression')
        if math_eq:
            targets.append(math_eq)
            target_types.append('equation')
    elif len(targets) == 1:
        if target_types[0] == 'expression' and math_eq:
            targets.append(math_eq)
            target_types.append('equation')
        elif target_types[0] == 'equation' and math_expr:
            targets.append(math_expr)
            target_types.append('expression')
    
    if len(targets) >= 2:
        if target_types[0] == 'equation' and target_types[1] == 'expression':
            targets[0], targets[1] = targets[1], targets[0]
            target_types[0], target_types[1] = target_types[1], target_types[0]
    return targets, target_types    