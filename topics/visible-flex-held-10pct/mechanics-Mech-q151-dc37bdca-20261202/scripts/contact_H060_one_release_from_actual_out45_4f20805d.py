"""Release one hand from the 45-degree state reached from A on the 0.6 mm fixed/free history."""
import argparse
import json
from pathlib import Path
import traceback
from unittest.mock import patch
from zipfile import ZipFile

# This owner establishes the original NumPy/BLAS profile before loading the numerical modules.
import contact_H060_first_return_current_products_disk_4f20805d as held
import contact_source_releases_measured_4f20805d as releases


def run(a):
    held.check(a.release_action == 'only' and held.digest(a.resume) == a.resume_sha256,
               'Different release operation or registered history')
    request = json.loads(a.resume.read_bytes())
    parent = request['release_parent']
    scripts = request['successor_implementations']
    held.check(scripts[Path(__file__).name] == held.digest(__file__) and
               not request['accepted_field_readback_indices'] and
               'optional_material_search' not in request,
               'Different release entry or held-state work')
    manifest = json.loads((held.BASE / request['receipt_path']).read_bytes())

    def process(history, sh, ex, cp, p, physical, low, high, probe, guard, measured_repeat=None):
        from contact_source_cycle_closure_4f20805d import select_releases

        index = parent['index']
        reasons, complete, aliases = select_releases(history, sh, cp, measured_repeat)
        held.check(index == 9 and set(reasons) == {index} and not complete and not aliases and
                   physical == request['physical_model'] and history.model == physical,
                   'Different eligible historical parent')
        held.check((p.h, p.gap, p.end, p.contact_radial, p.contact_angular, p.penalty)
                   == (.6, 'fixed', 'free', 96, 3072, 256.) and
                   ex.constraint_rows.shape == (6, 4131) and ex.W.shape == (4131, 4125),
                   'Different held material or fixture')
        original_zip = a.grid_dir / 'source-path-restart' / (str(request['artifact_id']) + '.zip')
        with ZipFile(original_zip) as archive:
            originals = {}
            for name, expected in parent['source_members'].items():
                data = archive.read(name)
                record = manifest['outputs'][name]
                held.check(record['sha256'] == expected and len(data) == record['bytes'] and
                           held.sha256(data).hexdigest() == expected,
                           'Different release registration or accepted source member ' + name)
                originals[name] = json.loads(data)
        selection = originals['phase_release_candidates.json']['parents'][str(index)]
        node = history.doc['nodes'][str(index)]
        x, d, detail = history.restore(index)
        source = originals['source_step_009.json']
        faces = originals['source_faces_009_source_predecessor.json']
        held.check(selection['node'] == node and selection['requested_hands'] == ['waist', 'polar'] and
                   selection['endpoint'] == detail['endpoint'] == parent['endpoint'] and
                   selection['reasons'] == reasons[index] and
                   detail['theta_deg'] == source['theta_deg'] == 45. and
                   detail['stationary_on_fine_rule'] and source['actual'] == detail['actual'] and
                   detail['operator_identity'] == faces['operator_identity'] == parent['operator'] and
                   source['selected_spectrum_classification'] == parent['held_stability'] and
                   held.raw(x) == faces['x_sha256'] == parent['x_sha256'] and
                   held.raw(d) == faces['d_sha256'] == parent['d_sha256'] and not d.any() and
                   detail['actual']['projected_inf'] <= p.gtol,
                   'Different accepted 45-degree field or release selection')
        member = history.doc['same_field_material'][high.name][parent['x_sha256']]
        held.check(high.name == 'g5t512' and member == parent['material'] and
                   manifest['outputs']['path_objects/' + member]['npy_raw_payload_sha256']['gradient.npy']
                   == parent['raw_material_g'], 'Different held material gradient')
        before = high.traversals
        _, gs, energy = high(x)
        held.check(high.traversals == before and held.raw(gs) == parent['raw_material_g'] and
                   abs(energy['shell_J'] - detail['actual']['shell_J']) < 2.e-12,
                   'Held material replay does not match the archived field')
        held.put(a.out / 'release_parent_replay.json', held.encoded(dict(
            hand=a.release_hand, loaded_index=index, loaded_theta_deg=45., source=parent,
            model=physical, new_parent_shell_traversals=high.traversals - before,
            held_stationarity=detail['actual']['projected_inf'],
            held_operator=detail['operator_identity'], full_held_cycle_available=complete)))
        result = releases.sample_parent(history, index, a.release_hand, sh, ex, cp, p,
                                        physical, low, high, probe, guard)
        row = dict(index=index, hand=a.release_hand, stage=result['stage'],
                   complete=result.get('complete', False))
        if row['complete']:
            ob = result['observed']
            row.update(state=result['attempts'][result['chosen']]['state'],
                       amplitude_ratio=ob['amplitude_ratio'], C_over_C0=ob['C_over_C0'],
                       potential_J=ob['total_potential_J'], projected_inf=ob['projected_inf'],
                       signed_finger_N=ob['finger_N'], spectrum=result['spectrum_classification'],
                       stationary_axes={k: v['stationary'] for k, v in result['source_axes'].items()})
        summary = dict(all_145_actual_loading_points_available=complete, release_selection=reasons,
                       identical_configuration_release_references=aliases, states=[row])
        held.put(a.out / 'source_releases_summary.json', held.encoded(summary))
        return summary

    with patch.object(releases, 'process', process):
        return held.run(a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('out', 'grid-dir', 'cache', 'plan', 'resume'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--resume-sha256', required=True)
    parser.add_argument('--release-action', choices=('only',), required=True)
    parser.add_argument('--release-hand', choices=('waist', 'polar'), required=True)
    parser.add_argument('--through-index', type=int, required=True)
    parser.add_argument('--minutes', type=float, default=270.)
    parser.add_argument('--tile-rings', type=int, default=4)
    parser.add_argument('--kernel-cache-mib', type=float, default=-1.)
    args = parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        args.out.mkdir(parents=True, exist_ok=True)
        held.save(args.out / 'failure_small.json', dict(type=type(error).__name__, message=str(error)[:500],
                                                       traceback=traceback.format_exc()[-2500:]))
        raise
