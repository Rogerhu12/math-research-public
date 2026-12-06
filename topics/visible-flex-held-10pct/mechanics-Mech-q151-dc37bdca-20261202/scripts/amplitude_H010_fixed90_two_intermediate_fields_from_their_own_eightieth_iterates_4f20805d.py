"""Continue the measured 3009-coordinate H010/90 fields at controls 0 and 4."""
from copy import copy
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import amplitude_H010_fixed90_full_and_fourth_controls_at_the_intermediate_material_level_4f20805d as physical
import amplitude_H010_fixed45_two_intermediate_fields_from_their_own_eightieth_iterates_4f20805d as saved


old, shared, radial, check = physical.middle, physical.shared, physical.radial, physical.require


def accepted_inputs(a, p, tmp, original):
    table = physical.curve.inputs.document(a, p['measured_source_table'])
    source = table['archives']['two_intermediate']
    check(source == p['numerical_archive'] and tuple(original['controls']) == physical.IDS == (0, 4),
          'Different original H010/90 measurements')
    result = {}
    path = tmp / 'measured_90_receipts.zip'
    old.archive.original.archived.archive_download(source, path)
    try:
        with ZipFile(path) as z:
            for i, steps in ((0, 87), (4, 82)):
                item = table['fields']['H010_90_i%02d_middle' % i]
                refs = item['whole_source_documents']
                check(item['archive'] == 'two_intermediate' and len(refs) == 1
                      and refs[0]['member'] == 'H010_fixed90_i%02d_actual_3009_and_3045.json' % i
                      and z.namelist().count(refs[0]['member']) == 1, 'Different quantitative receipt')
                record = saved.original_document(z, refs[0])
                observed = item['measurements']
                field = observed['current']
                fine = physical.curve.inputs.document(a, original['fine'][str(i)])
                check((record['degree'], record['h_mm'], record['index']) == (90, .1, i)
                      and record['archive'] == p['archive'] and record['physical_plan'] == p['physical_plan']
                      and record['current'] == field and field['iteration'] == 80
                      and record['source'] == observed['source'] == 'G3'
                      and not record['stationary'] and not observed['stationary']
                      and record['fine_field'] == fine['actual_field']
                      and record['fine_field']['iteration'] == steps, 'Different original 90-degree fields')
                result[i] = record
    finally:
        path.unlink(missing_ok=True)
    return result


def run(a, p, tmp):
    check(radial.sha(Path(physical.__file__)) == p['physical_worker'][1]
          and radial.sha(Path(saved.__file__)) == p['saved_iterate_reader'][1]
          and radial.sha(Path(saved.common.__file__)) == p['search_worker'][1]
          and saved.old is old and saved.common.old is old, 'Different material solver or Krylov search')
    original = shared.document(a, p['physical_plan'])
    results = accepted_inputs(a, p, tmp, original)
    original_restore = old.translation.translated(saved.restore, [
        ('two_saved_45_intermediate_fields.zip', 'two_saved_90_intermediate_fields.zip'),
        ('two_original_45_intermediate_states.json', 'two_original_90_intermediate_states.json'),
    ], physical=SimpleNamespace(CONTROLS=physical.IDS), __file__=__file__)

    def recover(case, ident, temp):
        original_restore(case, ident, temp, results, a.plan_sha)

    child = copy(a)
    child.plan = a.base / p['physical_plan'][0]
    child.plan_sha = p['physical_plan'][1]
    solve = old.translation.translated(physical.run, [
        ('restore=shared.held.native.bind(middle.restore,__file__=__file__)',
         'restore=restore_saved,corrector=build_corrector'),
    ], restore_saved=recover, build_corrector=saved.common.corrector)
    return solve(child, original, tmp)


if __name__ == '__main__':
    shared.held.native.bind(shared.held.joint.main, run=run)()
