"""Test both true angular shape means on the phase-cleared wide lapse."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import ctx

import r938_compare_both_true_wide_latitude_shape_means_with_the_entire_gauss_profile_of_a_registered_clock as shape


def main():
    parser = argparse.ArgumentParser()
    for name in ('config', 'input', 'out'):
        parser.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    cfg = json.loads(args.config.read_bytes())
    args.out.mkdir(exist_ok=True)
    started = time.perf_counter_ns()
    result = dict(status='reading fixed metric and both hard ports', prior_phase_cells_repeated=0, spatial_solves=0)

    def read(slot, field):
        pin = cfg[slot][field]
        path = args.input / slot / pin['name']
        raw = path.read_bytes()
        if len(raw) != pin['bytes'] or hashlib.sha256(raw).hexdigest() != pin['sha256']:
            raise ValueError('Archived metric or port identity changed')
        if path.suffix == '.json':
            return json.loads(raw)
        with np.load(path, allow_pickle=False) as data:
            return {key: data[key] for key in data.files}

    def save():
        result['inner_ns'] = time.perf_counter_ns() - started
        (args.out / 'summary.json').write_text(json.dumps(result, allow_nan=False) + '\n')

    save()
    try:
        ctx.prec = 144
        fits = read('new_lapse', 'controls')
        accepted = read('new_lapse', 'summary')['selected']
        native, definition = read('native', 'samples'), read('native', 'definition')
        cap = fits['cap']
        ring = int(fits['ring'])
        knots = fits['knots']
        rise = Fraction(*map(int, fits['rise']))
        gamma = Fraction(*map(int, fits['gamma']))
        if str(rise) != accepted['rise'] or str(gamma) != accepted['gamma'] or ring != 50:
            raise ValueError('Different registered lapse')
        build = shape.phase.gate.base.build
        origin = Fraction(float(native['t'][ring])) - Fraction(float(cap[-1])) * Fraction(float(knots[0]))
        edges = build.Edges(definition['controls'], origin, float(cap[-1]), float(cap[0]), float(cap[2]))
        profile = build.Profiles(edges, knots, cfg['phase']['K'])
        result.update(status='transporting true angular shape means', rise=str(rise), gamma=str(gamma),
                      cap=cap.tolist(), depths=[])
        for depth in cfg['mean_depths']:
            row = shape.transport(profile, fits['base_metric'], cap, rise, gamma, depth, 8)
            result['depths'].append(row)
            save()
            if row['strict']:
                break
        result.update(status='complete',
            scope='Necessary for an exact C2 isometry preserving these two oriented hard ports and satisfying reach >= diameter/10. A nonempty enclosure does not construct an immersion. No finite one-part-per-million exclusion follows from Codazzi here.')
        save()
    except BaseException as error:
        result.update(status='partial', error=repr(error), trace=traceback.format_exc())
        save()
        raise


if __name__ == '__main__':
    main()
