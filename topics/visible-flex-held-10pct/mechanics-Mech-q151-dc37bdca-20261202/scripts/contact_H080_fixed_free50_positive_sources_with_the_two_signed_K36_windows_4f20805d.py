"""Use the two registered K36 material windows in the 1869-direction positive source comparison."""
import argparse
from copy import copy
import json
from pathlib import Path
import traceback
from unittest.mock import patch

import contact_H080_fixed_free50_positive_shoulder_sources_at_its_measured_1024_field_4f20805d as positive

physical = positive.physical
half = positive.producer.old.prior
owner = half.owner


def run(args):
    registration = physical.signed([str(args.request), args.request_sha])
    physical.check(physical.digest(Path(positive.__file__)) == registration['positive_entry'][1],
                   'Different positive shoulder calculation')
    original = physical.signed(registration['positive_request'])
    first = physical.signed(original['first_windows'])
    physical.check(first['physical_archive'] == registration['original_archive'],
                   'Different original K36 window archive')

    old_field = half.field
    old_windows = owner.peak_windows
    stored = {}

    def read_first_field(a, plan, folder):
        physical.check(plan['archive'] == registration['original_archive'] and
                       all(plan['members'][name]['sha256'] == sha for name, sha in registration['original_member_hashes'].items()),
                       'Different K36 work, natural frame or measured output')
        result = old_field(a, plan, folder)
        parent = result[1]['model_contract']['parent']
        for name in ('new_material_work/identity.json', 'new_natural_frame/identity.json'):
            path = folder/name
            physical.check(physical.digest(path) == registration['original_member_hashes'][name] and
                           json.loads(path.read_bytes())['owner'] == parent,
                           'Different original K36 window owner in ' + name)
        physical.check(parent['plan'] == registration['original_parent_plan'] and parent['source'] == 'g5t512' and
                       parent['endpoint'] == first['parent_endpoint']['sha256'] and
                       (parent['A'], parent['W'], parent['H0']) ==
                       tuple(first['natural_frame'][key] for key in ('original_A','original_W','original_H0')),
                       'Different K36 parent, original coordinates or source')
        stored['parent'] = parent
        return result

    def signed_windows(shell, terminal):
        from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
        parent = stored['parent']
        preliminary, measured = old_windows(shell, terminal)
        windows = parent['material_windows']
        physical.check(shell.size == 1863 and shell.K == 36 and shell.M == 8 and shell.h == .8 and
                       terminal['endpoint_sha256'] == parent['endpoint'] and terminal['operator'] == parent['operator'] and
                       (terminal['final']['x_sha256'],terminal['final']['d_sha256']) == (parent['x'],parent['d']) and
                       measured == first['window_sites'] and len(preliminary.patches) == len(windows) == 2,
                       'Different measured K36 material peak, opposite pad or six directions')
        for i, (saved, rebuilt) in enumerate(zip(windows, preliminary.patches, strict=True)):
            physical.check(saved['label'] == rebuilt['label'] == 'K36_membrane_' + str(i) and
                           saved['source_peak'] == rebuilt['source_peak'] and saved['sigma0'] == rebuilt['sigma0'] and
                           saved['u0'] == rebuilt['u0'] == measured['window_centers'][i] and
                           saved['radius_to_equivalent_active_disk'] == rebuilt['radius_to_equivalent_active_disk'] == 2.5,
                           'Different location or support definition for the original K36 strain peak')
        exact = PeakWindows(windows)
        q = measured['strain_extremum']['q']
        values = exact.scalar_jets('shoulder',positive.np.full(2,q),positive.np.asarray(measured['window_centers']),-1)[0]
        physical.check(exact.size == 6 and exact.patches == windows and values.tolist() == measured['values'],
                       'Different signed K36 material sites at their measured centres')
        changes = [{k:[rebuilt[k],saved[k]] for k in saved if rebuilt[k] != saved[k]}
                   for saved, rebuilt in zip(windows, preliminary.patches, strict=True)]
        physical.save(args.out/'retained_K36_window_replay.json',dict(original_archive=registration['original_archive'],
            original_members=registration['original_member_hashes'],parent=parent,reconstructed_to_stored=changes))
        return exact, measured

    child = copy(args)
    child.plan = physical.BASE/registration['positive_request'][0]
    child.plan_sha256 = registration['positive_request'][1]
    # The original 1863-direction restorer writes its signed matrices before invoking peak_windows.
    with patch.object(half, 'field', read_first_field), patch.object(owner, 'peak_windows', signed_windows):
        return positive.run(child)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('request','out','grid-dir','cache'):
        cli.add_argument('--' + key, type=Path, required=True)
    cli.add_argument('--request-sha', required=True)
    cli.add_argument('--minutes', type=float, default=268.)
    cli.add_argument('--tile-rings', type=int, default=4)
    cli.add_argument('--kernel-cache-mib', type=float, default=0.)
    a = cli.parse_args()
    try:
        raise SystemExit(run(a))
    except Exception as exc:
        record = dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-4500:])
        for frame, _ in traceback.walk_tb(exc.__traceback__):
            if (frame.f_code.co_name == 'saved' and Path(frame.f_code.co_filename).name ==
                    'contact_H040_M16_pressure_footprint_correct_4f20805d.py' and str(exc) == 'Changed mathematical field or rule'):
                known, actual = frame.f_locals['doc']['owner'], frame.f_locals['owner']
                record['saved_block'] = str(frame.f_locals['folder'])
                record['owner_differences'] = {k:[known.get(k),actual.get(k)] for k in sorted(known.keys() | actual.keys())
                                               if k not in known or k not in actual or known[k] != actual[k]}
                break
        physical.save(a.out/'stop_1869_signed_K36_positive_sources.json',record)
        raise
