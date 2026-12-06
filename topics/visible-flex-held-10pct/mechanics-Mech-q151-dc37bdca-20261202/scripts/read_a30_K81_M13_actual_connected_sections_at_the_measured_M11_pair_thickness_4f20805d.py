"""Receive connected K81/M13 fixed-thickness sections and their signed energy differences."""
import argparse
import hashlib
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a90_original_M13_connected_pair_and_source_cursors_4f20805d as common

archive, require = common.original, common.require
OBSERVABLES = ('energy_J', 'membrane_J', 'bending_J', 'mid_abs', 'exterior_abs', 'interior_abs')
ROLES = ('minimum', 'saddle')
TAGS = ('G3', 'G5')


def adjacent(roots, prior, branches):
    comparison = {}
    for tag in TAGS:
        points = {role: roots[role]['by_rule'][tag] for role in ROLES}
        stage = prior['by_rule'][tag]
        delta = {key: points['saddle']['source_observables'][key] - points['minimum']['source_observables'][key]
                 for key in OBSERVABLES[:3]}
        old = stage['M11_saddle_minus_minimum']['energy_J']
        net = delta['energy_J']
        error = abs(net-old) / abs(net) if net else None
        endpoints = {}
        for role, new in points.items():
            previous = prior[role]['by_rule'][tag]
            values = {}
            for key in ('C_mm', 'k_N_per_mm') + OBSERVABLES:
                left = previous[key] if key in ('C_mm', 'k_N_per_mm') else previous['source_observables'][key]
                right = new[key] if key in ('C_mm', 'k_N_per_mm') else new['source_observables'][key]
                change = abs(right-left)
                values[key] = dict(M11=left, M13=right, absolute=change,
                                   relative_to_M13=change/abs(right) if right else None,
                                   passes_2pct=change <= .02*abs(right))
            endpoints[role] = values
        scales = {role: branches[role]['root']['accuracy']['local_energy_correction_scales'][tag] for role in ROLES}
        normalized = stage['normalized']
        comparison[tag] = dict(M11_barrier_J=old, M13_saddle_minus_minimum_J=delta, relative_to_M13=error,
                               barrier_within_2pct=net > 0 and error is not None and error <= .02,
                               endpoint_comparisons=endpoints, local_residual_scales=scales,
                               combined_local_scale_J=sum(row['fixed_face_residual_J'] + row['radial_residual_J'] for row in scales.values()),
                               same_angle_R=net/normalized['same_angle_reference_J'],
                               whole_family_R=net/normalized['whole_family_reference_J'],
                               local_dR_family_dlnh=-2*delta['membrane_J']/normalized['whole_family_reference_J'])
    return comparison


def receive_sections(z, registration, identity, report, result):
    """Reuse the validated fixed-section source member, parent and coordinate checks."""
    source = inspect.getsource(common.collect)
    marks = ("    ident = document('identity.json')", "    for name in sorted(names):",
             "    if r['accepted_pair'] is not None:")
    require(all(source.count(mark) == 1 for mark in marks), 'Unexpected common section archive reader')
    header_end, start, stop = (source.index(mark) for mark in marks)
    signature = 'def collect(z, p, job, physical, work, pair):'
    require(source.count(signature) == 1, 'Unexpected section reader arguments')
    header = source[:header_end].replace(signature, 'def checked(z, p, contract, r, result):')
    body = source[start:stop]
    for old, new, count in (("m['K'] == 65", "m['K'] == 81", 2), ("m['angle_deg'] == 90", "m['angle_deg'] == 30", 1),
                            ("root['fixed_section'] == 5296", "root['fixed_section'] == 6592", 1),
                            ("branch['status'] == 'measured_connected_root'",
                             "('status' not in branch or branch['status'] == 'measured_connected_root')", 1)):
        require(body.count(old) == count, 'Unexpected original fixed section or angle')
        body = body.replace(old, new)
    scope = dict(common.collect.__globals__)
    exec(compile(header+body+'    return roots\n', common.__file__+'::a30_K81_M13', 'exec'), scope)
    params = dict(registration, degree=30, h_mm=.00365, old_native_columns=5628, added_columns=972,
                  fixed_section_dimension=6592)
    return scope['checked'](z, params, identity, report, result)


def run(a, p):
    job = common.read_registered(p['producer_job'])
    archive.original(common.BASE/p['producer_entry'][0], p['producer_entry'][1])
    physics = common.read_registered(p['producer_request'])
    work = common.read_registered(physics['added_work_request'])
    old = common.read_registered(work['measured_pair'])
    registration = p['archive']
    require(job['script'] == Path(p['producer_entry'][0]).name and p['producer_request'][0] in job['args'] and
            p['producer_request'][1] in job['args'] and registration['archive_name'] ==
            'q151-extension-'+str(registration['run_id'])+'-1-'+job['name'], 'Different K81 connected-pair run')
    require((old['degree'], old['h_mm'], old['K'], old['M']) == (30, .00365, 81, 11) and
            old['measured_branch']['common_M11_middle'] == work['negative_middle'], 'Different original M11 roots')
    expected = hashlib.sha256(json.dumps([p['producer_request'][1], p['producer_entry'][1],
                physics['actual_work_archive']['archive_sha256'], physics['native_archive']['archive_sha256']],
                sort_keys=True).encode()).hexdigest()
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path = Path(folder)/'pair.zip'
        archive.archive_download(registration, path)
        with ZipFile(path) as z:
            names = set(z.namelist())
            require(len(names) == len(z.infolist()), 'Duplicate source archive member')
            identity = json.loads(z.read('identity.json')) if 'identity.json' in names else None
            require(identity is None or identity == dict(contract=expected, request_sha256=p['producer_request'][1]),
                    'Different connected-root identity')
            result = dict(archive=registration, contract=expected, identity=identity, degree=30, h_mm=.00365, K=81, M=13,
                          physical=6600, fixed_C_S=6592, original_pair=work['measured_pair'],
                          original_middle=work['negative_middle'], source_cursors={}, latest_states={}, interior=[],
                          branches={}, accepted_pair=None, status='original_pair_report_absent')
            if 'incomplete.json' in names:
                result['incomplete'] = json.loads(z.read('incomplete.json'))
            member = 'a30_K81_M13_actual_well_and_saddle.json'
            if member in names:
                raw = z.read(member)
                report = json.loads(raw)
                require(identity is not None and report['contract'] == expected and
                        (report['degree'], report['h_mm'], report['K'], report['M'], report['physical'], report['fixed_C_S']) ==
                        (30, .00365, 81, 13, 6600, 6592) and report['original_M11_middle'] == work['negative_middle'] and
                        report['native_frame']['natural_reference']['new_sha256'] == physics['native_M13']['matrix']['matrix_sha256'],
                        'Different wall, natural matrix, or connected negative parent')
                result.update(status=report.get('status'), report=dict(member=member, bytes=len(raw),
                              sha256=hashlib.sha256(raw).hexdigest()), native_frame=physics['native_M13'])
                roots = receive_sections(z, registration, expected, report, result)
                if len(roots) == 2:
                    require(roots['minimum']['C_mm'] > roots['saddle']['C_mm'], 'Reversed source-qualified roots')
                    pair = dict(common_M13_middle=report['shared_middle']['G5_state'],
                                by_rule=adjacent(roots, old, result['branches']))
                    if report['accepted_pair'] is not None:
                        require(report['accepted_pair'] == pair, 'Different endpoint, energy difference, or local residual scale')
                    result['accepted_pair'] = pair
                    result['pair_written_by_producer'] = report['accepted_pair'] is not None
                else:
                    require(report['accepted_pair'] is None, 'Paired barrier without two independently qualified roots')
    groups = {}
    for kind in ('source_cursors', 'latest_states'):
        for member, row in result.pop(kind).items():
            groups.setdefault(Path(member).parts[1], {}).setdefault(kind, {})[member] = row
    result['source_records'] = {}
    for name, group in sorted(groups.items()):
        path = a.out/'actual_K81_M13_source_records'/(name+'.json')
        path.parent.mkdir(exist_ok=True)
        archive.save(path, group)
        result['source_records'][name] = dict(member=path.relative_to(a.out).as_posix(), bytes=path.stat().st_size,
                                              sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    archive.save(a.out/'a30_K81_M13_actual_connected_sections_and_signed_barrier_at_00365.json', result)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('out', 'grid-dir', 'request'):
        cli.add_argument('--'+key, type=Path, required=True)
    cli.add_argument('--request-sha', required=True)
    args = cli.parse_args()
    run(args, common.read_registered([str(args.request), args.request_sha]))
