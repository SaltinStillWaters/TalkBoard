# NOTE: SHOULD HAVE ITS OWN INITIALIZER
import traceback
from logic.toast_widget import Toast
from .command_handler import COMMAND_HANDLERS, CommandContext
from initializer import NLP_PIPELINE
from .get_command import get_command
from .get_target import get_target
from .get_target import get_direction

# Gets the target exps and eqs, that the command is referring to using the dependency parser
def getTargetsAndTypes(command_ent, exp_eq_ents, exp_eq_list):
    try:
        target_indices, target_types = get_target(command_ent, exp_eq_ents)
        targets = [exp_eq_list[x]['text'] for x in target_indices] # add checker
    except Exception as ex:
        target_indices = []
        target_types = []
        targets = []
        print('Warning: no target expr/eqs. (Ignore if not needed)', ex) #remove ex if done error proofing
    
    return targets, target_types

def linker(board, audio_text: str, exp_eq_list: list[dict]):
    doc = NLP_PIPELINE(audio_text)
    
    print('doc ents:', doc.ents)
    command, packed_ents = get_command(doc, doc.ents, audio_text)
    targets, target_types = getTargetsAndTypes(command.get('ent'), packed_ents.get('exp_eq'), exp_eq_list)
    direction = get_direction(command.get('ent'), packed_ents.get('command_attribute', []))
    
    ctx = CommandContext(
        board=board,
        command=command,
        audio_text=audio_text,
        targets=targets,
        target_types=target_types,
        packed_ents=packed_ents,
        exp_eq_list=exp_eq_list,
        direction = direction
    )
    
    try:
        print(command, direction, targets, packed_ents, exp_eq_list)
        handler_fn = COMMAND_HANDLERS.get(command.get('text'))
        if handler_fn:
            handler_fn(ctx)
        else:
            print(f'No handlers for command: {command.get('text')}')
    except Exception as e:
        print(e)
        traceback.print_exc()
        Toast('Please try again.', 2000, ctx.board.parent)