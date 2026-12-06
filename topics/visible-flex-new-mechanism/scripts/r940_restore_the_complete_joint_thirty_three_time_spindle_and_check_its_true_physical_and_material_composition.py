"""Recover the continuous spindle from the accepted 33-time physical and material controls."""
import json
from pathlib import Path
import sys
import time
import numpy as np

import r940_apply_the_true_joint_spatial_fields_and_translating_material_discs_to_all_thirty_three_spindle_times_and_compare_ball_signs_on_identical_physical_sites as joint


def registered(cfg, src):
    parent_cfg = joint.earlier.physical.original.endpoint.parent_definition(cfg)
    parent = joint.earlier.registered(parent_cfg, src)
    material = joint.read(src / cfg['material'])
    groups = {j: joint.physical(src / name) for j, name in cfg['spatial']}
    with np.load(src / cfg['time_table'], allow_pickle=False) as table:
        ts = table['times']
    if len(ts) != 33 or ts[0] != 0 or ts[-1] != 1 or np.any(np.diff(ts) <= 0):
        raise ValueError('Invalid physical time parameter')
    return joint.Movie(parent, material, groups, ts)


def main(cfg, src, out):
    start = time.perf_counter()
    root = Path(__file__).resolve().parents[1]
    definition = json.loads((root / cfg['physical_config']).read_text())
    movie = registered(definition, src)
    records = []
    for j, fields in sorted(movie.groups.items()):
        t = float(movie.physical_times[j])
        active = movie.active(t)
        if len(active) != 1 or not np.all(active[0][2] == 1):
            raise ArithmeticError('A registered spatial layer lost its active hard clearance')
        for layout in (0, 1):
            name = f'accepted-joint-physical-and-material-spindle-site-{j}-{layout}.npz'
            data = joint.read(src / name)
            ids = np.unique(np.r_[np.linspace(0, len(data['x']) - 1, 11, dtype=int),
                                  np.argsort(abs(data['K']).max(axis=1))[-7:]])
            true = joint.joined.changed.evaluated(movie, t, data['x'][ids], data['u'][ids])
            err = float(np.max(abs(true - data['W'][:,ids]) / (1 + abs(true))))
            if err > 2e-7:
                raise ArithmeticError(('Physical or material two-jet mismatch', j, layout, err))
            records.append(dict(index=j, time=t, layout=layout, checked=len(ids), relative_six_jet_error=err))
    result = dict(rows=records, times=movie.physical_times.tolist(), material_bound=float(movie.bound),
                  seconds=time.perf_counter()-start)
    (out/'summary.json').write_text(json.dumps(result) + '\n')
    print('REGISTERED_COMPLETE_JOINT_THIRTY_THREE_SPINDLE', json.dumps(result), flush=True)


if __name__ == '__main__':
    main(json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2]), Path(sys.argv[3]))
