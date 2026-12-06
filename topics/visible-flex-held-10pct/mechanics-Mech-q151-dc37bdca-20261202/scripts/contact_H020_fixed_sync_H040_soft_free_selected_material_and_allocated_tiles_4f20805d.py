"""Resume an actual H2 fixed/synchronous or H4 compliant/free control with its own source fields."""
import argparse
from contextlib import ExitStack
import hashlib
import inspect
import json
from pathlib import Path
import traceback
from unittest.mock import patch

import contact_H020_fixed_sync_H040_soft_free_639_archive_search_4f20805d as producer
import contact_H040_fixed_free_H080_soft_sync_selected_material_from_221_4f20805d as selected

HERE = Path(__file__).resolve()
old = producer.original.archives
PRODUCER = '376323cceb3325fad012abd94f77d0926fec46b0ad6ded4bf7aa66297d2f9a1c'
SELECTED = '6ffc8bbf9d217406ee3c35d52e9e873b77e78289b394f9fa5137719099678be8'
DIRECT_MAP = 'd07de60cc431ade21cbbfa788cee87a268d125554197ba2896985d14e5411f34'


def attach_reads(read, history, identity, model, param):
    from contact_previous_G5_early_trial_and_independent_material_4f20805d import record_independent_calls

    old.check(history.model == model and hashlib.sha256(json.dumps(model,sort_keys=True).encode()).hexdigest() == identity
              and model['source_rule'] == 'g5t512', 'Different original material source')
    if model['fixture'] == 'H040-compliant-free':
        old.check(param.h == .4 and model['spring_coordinates'] == 2, 'Different original compliant/free control')
        ownership = dict(chart_source=model['geometry'],material_capture=model['capture'])
    else:
        old.check(model['fixture'] == 'fixed-sync' and model['h_mm'] == param.h == .2
                  and model['spring_coordinates'] == 0, 'Different original fixed/synchronous control')
        ownership = dict(chart_source=model['source_geometry'],material_capture=model['material'])
    return record_independent_calls(read,history,identity,ownership,param.h)


def run(args):
    import contact_639_first_return_4f20805d as common
    import contact_synchronous_budget_frames_to_actual_natural_A_cycles_4f20805d as synchronous

    old.check(old.digest(producer.__file__) == PRODUCER and old.digest(selected.__file__) == SELECTED
              and selected.old is old and all(old.digest(HERE.with_name(name)) == digest
              for name,digest in selected.SOURCES.items()), 'Different registered measured-source continuation')
    before = "'scripts/'+HERE.name: digest(HERE)}"
    active = old.changed(producer.run,[(before,"'scripts/'+HERE.name: digest(HERE), "
                                             "'scripts/'+current.name: digest(current)}")],current=HERE)
    restore_physical = old.restore
    installed = producer.search.install_search
    change = old.changed

    def after_freeze(stack,a,registration):
        installed(stack,a,registration)
        from contact_639_save_selected_materials_for_the_original_history_4f20805d import keep_selected_matrix
        keep_selected_matrix(stack,a.out)
        if registration['owner_module'] == synchronous.__name__:
            import contact_639_first_use_full_rule_private_mapping_4f20805d as direct
            old.check(old.digest(direct.__file__) == DIRECT_MAP, 'Different registered tile transport')
            direct.install(stack)

    def retained(function,replacements,**scope):
        if function is common.follow or function is synchronous.execute:
            indent = '        ' if function is common.follow else '            '
            replacements = [*replacements, selected.read_at_original_points(indent)]
            scope['attach_reads'] = attach_reads
        return change(function,replacements,**scope)

    with ExitStack() as stack:
        stack.enter_context(patch.object(old,'changed',retained))
        stack.enter_context(patch.object(old,'restore',lambda a,r:selected.restore(a,r,restore_physical)))
        stack.enter_context(patch.object(producer.search,'install_search',after_freeze))
        return active(args)


if __name__ == '__main__':
    source = inspect.getsource(producer)
    marker = "if __name__=='__main__':"
    old.check(source.count(marker) == 1, 'Different original command line')
    exec(compile(source[source.index(marker):],str(HERE)+'::command_line','exec'),
         dict(__name__='__main__',argparse=argparse,Path=Path,run=run,original=producer.original,traceback=traceback))
