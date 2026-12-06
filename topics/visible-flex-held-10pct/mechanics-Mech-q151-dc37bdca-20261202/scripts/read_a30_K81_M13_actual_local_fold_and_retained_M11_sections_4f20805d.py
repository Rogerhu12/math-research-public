"""Recover the local K81/M13 fold and any partially measured source sections at 30 degrees."""
import argparse
import inspect
from pathlib import Path

import read_K81_and_affine60_actual_M11_fold_source_sections_4f20805d as original

archive, signed, require = original.archive, original.signed, original.require


def run(a, registration):
    physical = signed.read_registered(registration['producer_request'])
    old = signed.read_registered(physical['measured_M11'])
    require(tuple(physical['physical_frame']) == (30,81,5628,5620,6600,6592,.05) and
            old['status'] == 'two_source_local_fold_candidates' and old['K'] == 81 and old['M'] == 11 and
            old['degree'] == 30 and old['local_fold_h_mm'] == physical['old_h_mm'] and
            old['report_sha256'] == physical['old_relation_sha256'], 'Different measured K81/M11 fold')
    for tag in original.RULES:
        row = signed.read_registered(physical['source_tables'][tag])
        saved = signed.read_registered(physical['saved_sections'][tag])
        parent = physical['old_centers'][tag]
        require(old['measured_centers'][tag]['sha256'] == physical['source_tables'][tag][1] and
                parent['state'] == row['npz_sha256'] == saved['state']['checkpoint_sha256'] and
                parent['x'] == row['x_sha256'] == saved['state']['x_sha256'] and
                parent['H'] == row['full_tangent']['H_sha256'] and parent['index'] == saved['full_section']['sha256'] and
                saved['full_section']['completed'] == saved['full_section']['total'] == original.RULES[tag] and
                saved['state']['one_mm_radial_lift_sha256'] == physical['old_C_lift'] and
                saved['state']['fixed_section_D_sha256'] == physical['old_D'], 'Different retained fold source')
    program = inspect.getsource(original.collect)
    changes = (
        ("(30,81,4656,4648,5628,5620,.05), (60,65,3745,3736,4525,4516,.028)", "(30,81,5628,5620,6600,6592,.05),", 1),
        ("K=K,M=11", "K=K,M=13", 1),
        ("m['M']==11", "m['M']==13", 1),
        ("embedded_M9_fold_in_M11", "embedded_M11_fold_in_M13", 2),
        ("original_M9_and_initial_M11_sections.json", "original_K81_M11_and_initial_M13_sections.json", 1),
        ("initial['original_affine_chord']==physical.get('original_affine_chord')", "degree == 30 and physical.get('original_affine_chord') is None", 1),
        ("initial['initial_M11_sections']", "initial['initial_M13_sections']", 1),
        ("step['source']['index_sha256']", "step['physical_source']['index_sha256']", 1),
        ("'adjacent_M9_M11'", "'adjacent_M11_M13'", 1),
    )
    for before, after, count in changes:
        require(program.count(before) == count, 'Changed measured fold reader: ' + before)
        program = program.replace(before, after)
    space = dict(original.collect.__globals__)
    exec(compile(program, original.__file__ + '::K81_M13_actual_sections', 'exec'), space)
    writer = inspect.getsource(original.run)
    before = "'actual_M11_fold_and_retained_material_sections.json'"
    require(writer.count(before)==1,'Different material readback writer')
    writer = writer.replace(before,"'actual_K81_M13_fold_and_retained_M11_sections.json'")
    output = dict(original.run.__globals__, collect=space['collect'])
    exec(compile(writer, original.__file__ + '::K81_M13_actual_fold', 'exec'), output)
    return output['run'](a, registration)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ('grid-dir','out','request'):
        parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    args = parser.parse_args()
    entry = signed.read_registered([str(args.request), args.request_sha])
    archive.original(Path(original.__file__), entry['reader_sha256'])
    run(args, entry)
