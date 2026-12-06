"""Continue both H010/45 intermediate fields from their own measured 80th iterates."""
from copy import copy
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import amplitude_H010_fixed45_full_and_fourth_controls_at_the_intermediate_material_level_4f20805d as physical
import amplitude_H020_fixed60_full_intermediate_field_after_its_eightieth_measured_iterate_4f20805d as common

old, shared, radial, check = physical.previous, physical.shared, physical.radial, physical.require
archive = old.archive


def original_document(z, ref):
    raw, observed = archive.raw(z, ref['member'], ref['sha256'])
    check(observed == ref, 'Different archived document')
    return json.loads(raw)


def check_saved(z, ident, i, result):
    key = str(i)
    prefix = 'fields/i%02d/' % i
    contract = archive.signature([ident, i])
    check(original_document(z, result['identity_member']) == ident and ident == result['identity'],
          'Different original fixed controls or H010 natural matrix')
    initial = original_document(z, result['original_member'])
    ptr = original_document(z, result['progress_member'])
    table = original_document(z, result['summary_member'])
    field = result['current']
    check(initial['contract'] == ptr['contract'] == contract and initial['source'] == result['original_sources']
          and table[key] == result['summary'] and ptr['field'] == table[key]['current'] == field
          and table[key]['stationary'] is False and result['stationary'] is False
          and ptr['source'] == result['source'] == 'G3' and len(ptr['history']) == field['iteration'] == 80
          and prefix + 'material_midpoint_responses.json' not in z.namelist(), 'Different current field')
    arrays, ref = archive.arrays(z, prefix + field['member'], field['sha256'])
    with arrays:
        check(ref == result['field_member'] and str(arrays['contract']) == contract and int(arrays['iteration']) == 80
              and arrays['x'].shape == arrays['g'].shape == (3009,)
              and radial.digest(arrays['x']) == field['x_sha256'] and radial.digest(arrays['g']) == field['g_sha256'],
              'Different saved displacement or material force')
    for tag, total in [('G3', 328), ('G5', 556)]:
        owner = initial['source'][tag]['measured_original_source']
        member = prefix + 'sources/%s-%d-%s.npz' % (tag, owner['source_rule']['nt'], field['x_sha256'])
        cursor = result['source_cursors'][tag]
        if tag == 'G5':
            check(not cursor['available'] and cursor['total'] == total and member not in z.namelist(), 'Different G5 coverage')
            continue
        bank, ref = archive.arrays(z, member, cursor['member']['sha256'])
        with bank:
            check(cursor['available'] and cursor['done'] == cursor['total'] == total == int(bank['done'])
                  and ref == cursor['member'] and str(bank['contract']) == cursor['contract']
                  and bank['gradient'].shape == (3009,) and radial.digest(bank['gradient']) == field['g_sha256'] == cursor['gradient_sha256'],
                  'Different complete G3 source at the saved field')
    return dict(index=i, contract=contract, current=field, progress=result['progress_member'],
                sources=result['source_cursors'], last_accepted=result['last_accepted'])


def restore(a, ident, temp, results, plan_sha):
    if a.resume:
        child = copy(a)
        child.plan_sha = plan_sha
        shared.held.native.bind(old.restore, __file__=__file__)(child, ident, temp)
        return
    local = temp / 'two_saved_45_intermediate_fields.zip'
    source = results[0]['archive']
    archive.original.archived.archive_download(source, local)
    try:
        with ZipFile(local) as z:
            members = z.namelist()
            check(len(set(members)) == len(members), 'Duplicate archived member')
            controls = [check_saved(z, ident, i, results[i]) for i in physical.CONTROLS]
            prefixes = tuple('fields/i%02d/' % i for i in physical.CONTROLS)
            for member in members:
                if member.startswith(prefixes) and member.endswith(('.npz', '.json', '.jsonl')):
                    relative = Path(member)
                    check(not relative.is_absolute() and '..' not in relative.parts, 'Unsafe archive member')
                    archive.store(a.out / relative, z.read(member))
            radial.save(a.out / 'two_original_45_intermediate_states.json',
                        dict(archive=source, controls=controls, previous_HVP_cap=3, maximum_HVPs=24))
    finally:
        local.unlink(missing_ok=True)


def run(a, p, tmp):
    check(radial.sha(Path(physical.__file__)) == p['physical_worker'][1]
          and radial.sha(Path(common.__file__)) == p['search_worker'][1] and common.old is old,
          'Different intermediate solver or search method')
    original = shared.document(a, p['physical_plan'])
    results = {i:physical.curve.inputs.document(a, p['control_results'][str(i)]) for i in physical.CONTROLS}
    check(tuple(original['controls']) == physical.CONTROLS == (4, 0), 'Different fixed controls')
    for i, result in results.items():
        check(result['index'] == i and result['degree'] == 45 and result['h_mm'] == .1
              and result['archive'] == p['archive'] and result['physical_plan'] == p['physical_plan']
              and result['current'] == p['previous_fields'][str(i)] and not result['stationary']
              and result['fine_field'] == original['fields'][str(i)]['fine'] and result['fine_field']['iteration'] == 81,
              'Different quantitative source or accepted finer field')
    child = copy(a)
    child.plan = a.base / p['physical_plan'][0]
    child.plan_sha = p['physical_plan'][1]

    def recover(case, ident, temp):
        restore(case, ident, temp, results, a.plan_sha)

    solve = old.translation.translated(physical.run, [
        ('restore=shared.held.native.bind(previous.restore,__file__=__file__)',
         'restore=restore_saved,corrector=build_corrector'),
    ], restore_saved=recover, build_corrector=common.corrector)
    return solve(child, original, tmp)


if __name__ == '__main__':
    shared.held.native.bind(shared.held.joint.main, run=run)()
