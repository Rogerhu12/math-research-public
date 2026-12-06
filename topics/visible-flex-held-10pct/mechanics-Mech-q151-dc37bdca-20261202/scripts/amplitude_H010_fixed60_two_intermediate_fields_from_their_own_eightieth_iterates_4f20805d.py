"""Continue the two measured H.1/60 intermediate fields with their original 3009 coordinates."""
from copy import copy
from pathlib import Path

import amplitude_H010_fixed60_full_and_fourth_controls_at_the_intermediate_material_level_4f20805d as physical
import amplitude_H010_fixed45_two_intermediate_fields_from_their_own_eightieth_iterates_4f20805d as saved

old, shared, radial, check = physical.previous, physical.shared, physical.radial, physical.require


def run(a, p, tmp):
    check(radial.sha(Path(physical.__file__)) == p['physical_worker'][1]
          and radial.sha(Path(saved.__file__)) == p['saved_iterate_reader'][1]
          and radial.sha(Path(saved.common.__file__)) == p['search_worker'][1]
          and saved.old is old and saved.common.old is old, 'Different source reader or search')
    original = shared.document(a, p['physical_plan'])
    results = {i: physical.curve.inputs.document(a, p['control_results'][str(i)]) for i in physical.CONTROLS}
    check(tuple(original['controls']) == physical.CONTROLS == (0, 4), 'Different H.1 controls')
    for i, steps in ((0, 82), (4, 24)):
        record = results[i]
        check(record['index'] == i and record['degree'] == 60 and record['h_mm'] == .1
              and record['archive'] == p['archive'] and record['physical_plan'] == p['physical_plan']
              and record['current'] == p['previous_fields'][str(i)] and not record['stationary']
              and record['fine_field'] == original['fields'][str(i)]['fine']
              and record['fine_field']['iteration'] == steps, 'Different original 60-degree fields')
    original_restore = old.translation.translated(saved.restore, [
        ('two_saved_45_intermediate_fields.zip', 'two_saved_60_intermediate_fields.zip'),
        ('two_original_45_intermediate_states.json', 'two_original_60_intermediate_states.json'),
    ], physical=physical, __file__=__file__)

    def recover(case, identity, temp):
        original_restore(case, identity, temp, results, a.plan_sha)

    child = copy(a)
    child.plan = a.base / p['physical_plan'][0]
    child.plan_sha = p['physical_plan'][1]
    solve = old.translation.translated(physical.run, [
        ('restore=shared.held.native.bind(previous.restore,__file__=__file__)',
         'restore=restore_saved,corrector=build_corrector'),
    ], restore_saved=recover, build_corrector=saved.common.corrector)
    return solve(child, original, tmp)


if __name__ == '__main__':
    shared.held.native.bind(shared.held.joint.main, run=run)()
