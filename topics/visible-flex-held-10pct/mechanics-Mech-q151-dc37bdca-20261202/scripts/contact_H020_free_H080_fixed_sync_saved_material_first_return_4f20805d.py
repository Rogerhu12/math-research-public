"""Continue three held histories from their own material states and measured search operators."""
import argparse
from contextlib import ExitStack
import hashlib
import inspect
import json
from pathlib import Path
from unittest.mock import patch

import contact_H020_free_H080_fixed_sync_639_archive_search_4f20805d as producer
import contact_H040_fixed_free_H080_soft_sync_selected_material_from_221_4f20805d as selected

HERE = Path(__file__).resolve()
old = producer.previous.archived
ORIGINAL = '38a42d9b402e99c1066993c24edcc26912195630302bf2549d993dce0e2c705d'
SELECTED = '6ffc8bbf9d217406ee3c35d52e9e873b77e78289b394f9fa5137719099678be8'


def attach_reads(read, history, identity, model, param):
    from contact_previous_G5_early_trial_and_independent_material_4f20805d import record_independent_calls

    known = {(.2, 'fixed', 'free'): 0, (.2, 'compliant', 'free'): 2, (.8, 'fixed', 'sync'): 0}
    fixture = tuple(model['fixture'])
    old.check(history.model == model and fixture in known and fixture[0] == param.h and
              model['spring_coordinates'] == known[fixture] and model['source_rule'] == 'g5t512' and
              hashlib.sha256(json.dumps(model,sort_keys=True).encode()).hexdigest() == identity,
              'Different material owner for the independent source')
    owner = dict(chart_source=dict(frame=model['frame'], native=model['native']), material_capture=model['geometry'])
    return record_independent_calls(read, history, identity, owner, param.h)


def run(a):
    import contact_639_first_return_4f20805d as common

    old.check(old.digest(producer.__file__) == ORIGINAL and old.digest(selected.__file__) == SELECTED and
              all(old.digest(HERE.with_name(path)) == digest for path, digest in selected.SOURCES.items()) and
              selected.old is old, 'Different material continuation or source')
    accepted = "'scripts/'+HERE.name: digest(HERE)}"
    current = old.changed(producer.run, [(accepted, "'scripts/'+HERE.name: digest(HERE), "
                          "'scripts/'+current_file.name: digest(current_file)}")], current_file=HERE)
    original_restore = old.restore
    original_install = producer.search.install_search
    original_change = old.changed

    def after_freeze(stack, args, registration):
        original_install(stack, args, registration)
        from contact_639_save_selected_materials_for_the_original_history_4f20805d import keep_selected_matrix
        keep_selected_matrix(stack, args.out)

    def change(function, replacements, **scope):
        if function is common.follow:
            replacements = [*replacements, selected.read_at_original_points('        ')]
            scope['attach_reads'] = attach_reads
        return original_change(function, replacements, **scope)

    def restore(args, registration):
        return selected.restore(args, registration, original_restore)

    with ExitStack() as stack:
        stack.enter_context(patch.object(old, 'restore', restore))
        stack.enter_context(patch.object(old, 'changed', change))
        stack.enter_context(patch.object(producer.search, 'install_search', after_freeze))
        return current(a)


if __name__ == '__main__':
    source = inspect.getsource(producer)
    main = "if __name__ == '__main__':"
    old.check(source.count(main) == 1, 'Different original command line')
    exec(compile(source[source.index(main):], str(HERE)+'::command_line', 'exec'),
         dict(__name__='__main__', argparse=argparse, Path=Path, run=run, previous=producer.previous))
