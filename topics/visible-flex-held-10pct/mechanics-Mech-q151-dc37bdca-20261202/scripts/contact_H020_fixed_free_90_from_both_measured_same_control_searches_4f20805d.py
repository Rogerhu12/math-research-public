"""Select the 90-degree fixed-gap free-yaw state using its two archived 639-coordinate searches."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import traceback
from unittest.mock import patch

import contact_H020_two_free_yaw_from_measured_85_and_saved_90_trials_4f20805d as parent

HERE = Path(__file__).resolve()
PARENT = '4a217235e248f73b87400fa3483d1a0710ef952e82bf07a98197c37416783444'
READER = '88706be6aba1cb54cdcf20d99767bd680aaa175ebac92125d05a36dec243a78b'
check = parent.require


def run(a):
    old = parent.previous.history.old
    digest = parent.previous.digest
    check(digest(Path(parent.__file__).read_bytes()) == PARENT and digest(a.resume.read_bytes()) == a.resume_sha256,
          'Different fixed/free 90-degree search request')
    reg = json.loads(a.resume.read_bytes())
    path, source_sha = reg['producer_entry']
    actual = parent.previous.ROOT / path
    check(source_sha == digest(actual.read_bytes()) and actual.resolve() in (Path(parent.__file__).resolve(), HERE)
          and a.through_index == 144 and tuple(reg['physical_model']['fixture']) == (.2, 'fixed', 'free')
          and (reg['allowed_shell'], reg['spring_coordinates']) == (633, 0), 'Different fixed/free material space')
    spec = reg['checked_90_source']
    source = (parent.previous.ROOT / spec['path']).read_bytes()
    check(len(source) == spec['bytes'] and digest(source) == spec['sha256'] == READER, 'Different two-candidate receipt')
    doc = json.loads(source)
    expected = reg['actual_candidates']
    check(expected == doc['next_actual_candidates'],
          'Different retained 90-degree states')
    prior_stop = parent.actual_stop
    def check_stop(args, registration, archive, names, history, pointer_raw, deaths):
        check(prior_stop(args, registration, archive, names, history, pointer_raw, deaths), 'Different original stop')
        if actual.resolve() == HERE:
            return True
        check(registration['archive_id'] == 15996552992 and digest(pointer_raw) == 'dc618df07cc6fbbfcd3b0bae4be414b928ae2e2b16c161c87d14ac1be254ec3f'
              and set(map(int,history['nodes'])) == set(range(18)) and history['physical_model'] == reg['physical_model']
              and any(n == 'failure_chronological_archive.json' and v['type'] == 'TimeoutError' for n,v in deaths),
              'Different actual interrupted 90-degree control')
        row = history['nodes']['17']
        accepted = history['candidates']['17/'+row['selected']]
        check(accepted['completed'] and 'path_objects/'+accepted['state'] == 'path_objects/6904ca6a775e905895a25a92f72cc7b60e572b28d03ed0f0c195e08b4fc1e114.npz',
              'Different accepted 85-degree parent')
        candidates = {k:v for k,v in history['candidates'].items() if v['index'] == 18}
        check(set(candidates) == set(expected) == {'18/source_predecessor','18/same_control_native'}
              and candidates['18/source_predecessor']['completed'] and not candidates['18/same_control_native']['completed'],
              'Different finished and unfinished searches')
        for name, previous in candidates.items():
            check(all(previous.get(k) == value for k,value in expected[name].items()) and previous['rule'] == 'g5t512'
                  and 'path_objects/'+previous['state'] in names and 'materials/saved_g5_'+previous['x_sha256']+'.npz' in names,
                  'Different saved candidate or material derivative')
        check((candidates['18/source_predecessor']['seed_x'], candidates['18/source_predecessor']['seed_d']) ==
              (accepted['x_sha256'], accepted['d_sha256']), 'Different predecessor of the completed search')
        return True

    import contact_639_first_return_4f20805d as chronology
    original = old.changed
    loop = '        for i in range(a.through_index+1):'
    def bounded(fn, edits, **environment):
        if fn is chronology.follow:
            edits = [*edits, (loop, '        a.through_index=18\n'+loop)]
        return original(fn, edits, **environment)
    with patch.object(parent, 'HERE', actual), patch.object(parent, 'actual_stop', check_stop), patch.object(old, 'changed', bounded):
        return parent.run(a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ('registration','resume','cache','grid-dir','out'):
        parser.add_argument('--'+field, type=Path, required=True)
    for field in ('registration', 'resume'):
        parser.add_argument('--'+field+'-sha256', required=True)
    parser.add_argument('--through-index', type=int, choices=range(145), default=144)
    parser.add_argument('--kernel-cache-mib', type=float, default=-1.)
    parser.add_argument('--tile-rings', type=int, default=4)
    parser.add_argument('--minutes', type=float, default=270.)
    opts = parser.parse_args()
    try:
        raise SystemExit(run(opts))
    except Exception as error:
        opts.out.mkdir(parents=True, exist_ok=True)
        parent.previous.history.old.shared.save(opts.out/'failure_chronological_archive.json',dict(
            type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-6000:]))
        raise
