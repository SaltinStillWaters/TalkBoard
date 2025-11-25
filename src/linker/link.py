# NOTE: SHOULD HAVE ITS OWN INITIALIZER
import traceback
from logic.toast_widget import Toast
from .command_handler import COMMAND_HANDLERS, CommandContext
from initializer import NLP_PIPELINE
from .get_command import get_command
from .get_target import get_target
from .get_target import get_direction

from spacy import displacy
import time

# Gets the target exps and eqs, that the command is referring to using the dependency parser
def getTargetsAndTypes(command_ent, exp_eq_ents, exp_eq_list, doc):
    try:
        targets_dict = get_target(command_ent, exp_eq_ents, doc)
        # print(targets_dict)
        target_index = targets_dict.get('target_index')
        if target_index is not None:
            main_target = exp_eq_list[targets_dict.get('target_index')].get('text')
            main_type = exp_eq_list[targets_dict.get('target_index')].get('type')
        else:
            main_target = None
            main_type = None
        
        respect_index = targets_dict.get('respect_index')
        if respect_index is not None:
            respect_target = exp_eq_list[targets_dict.get('respect_index')].get('text')
            respect_type = exp_eq_list[targets_dict.get('respect_index')].get('type')
        else:
            respect_target = None
            respect_type = None
            
    except Exception as ex:
        main_target = None
        main_type = None
        respect_target = None
        respect_type = None
        traceback.print_exc()
        print('Warning: no target expr/eqs. (Ignore if not needed)', ex) #remove ex if done error proofing
    
    return main_target, main_type, respect_target, respect_type

def linker(board, audio_text: str, exp_eq_list: list[dict]):
    a = time.time()
    doc = NLP_PIPELINE(audio_text)

    # print('doc ents:', doc.ents)
    command, packed_ents = get_command(doc, doc.ents, audio_text)
    main_target, main_type, respect_target, respect_type = getTargetsAndTypes(command.get('ent'), packed_ents.get('exp_eq'), exp_eq_list, doc)
    direction = get_direction(command.get('ent'), packed_ents.get('command_attribute', []))

    html = displacy.render(doc, style="ent", page=True)  # page=True adds full HTML structure

    # Save to an HTML file
    with open("entities.html", "w", encoding="utf-8") as f:
        f.write(html)

    html = displacy.render(doc, style="dep", page=True)  # page=True adds full HTML structure

    # Save to an HTML file
    with open("dep.html", "w", encoding="utf-8") as f:
        f.write(html)

    ctx = CommandContext(
        board=board,
        command=command,
        audio_text=audio_text,
        main_target=main_target,
        main_type=main_type,
        respect_target=respect_target,
        respect_type=respect_type,
        packed_ents=packed_ents,
        exp_eq_list=exp_eq_list,
        direction = direction
    )
    
    try:
        print(
            "\nPOST PROCESSING:"
            "\ncommand:\n\t", command,
            "\ndirection:\n\t", direction,
            "\nmain_target:\n\t", main_target,
            "\nrespect_target:\n\t", respect_target,
            "\npacked_ents:\n\t", packed_ents,
            "\nexp_eq_list:\n\t", exp_eq_list,
        )

        handler_fn = COMMAND_HANDLERS.get(command.get('text'))
        if handler_fn:
            handler_fn(ctx)
        else:
            print(f"No handlers for command: {command.get('text')}")
    except Exception as e:
        print(e)
        traceback.print_exc()
        Toast('Please try again.', 2000, ctx.board.parent)
    print('POST ASR TIME:', time.time() - a)