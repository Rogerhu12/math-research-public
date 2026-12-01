"""Optimize complete R453 positions for the original frozen metric 03bc."""
import argparse
import json
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import numpy as np


def module(name):
    spec = spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    value = module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


REPLAY = module('3f95_r262_6c751_frozen_gram_run')
METRIC = '03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8'


class Run(REPLAY.Run):
    grids = [(12,9,2,18,97,7,3),(24,13,3,22,117,9,3),(48,17,4,27,141,11,3)]
    extra_solver = ()

    def tube_radius(self, physical, archive, run):
        return '.367'

    def result(self, label, condition):
        records = []
        with (self.directory / (label + '.log')).open() as file:
            for line in file:
                try:
                    value = json.loads(line)
                except ValueError:
                    continue
                if isinstance(value, dict) and condition(value):
                    records.append(value)
        if len(records) != 1:
            raise ValueError(('expected one terminal record', label, len(records)))
        return records[0]

    def after_replay(self, fields, exterior, reference, factory, discovery, run):
        frozen = self.source / '3f95_r262_frozen_discovery_family.py'
        solve = '3f95_r262_corotating_registered.py'
        fixed = ['--parent', discovery, '--reference', discovery, '--family-factory', frozen,
                 '--family-inputs', factory, discovery, reference, exterior, exterior, reference,
                 '--basis-rotation-rate', 1, '--compact-edge', '--normal-pose',
                 '--material-witness', 'triangle', '--material-floor', '.18351',
                 '--material-headroom', '.00003', '--diameter-search', '3.67',
                 '--curvature-search', '2.72479', *self.extra_solver]
        physical = ['--factory', factory, '--exterior', exterior, '--reference', reference,
                    '--discovery', discovery]
        fixture = fields / 'fixed-03bc-physical-fixture'
        run(fixture.name, solve, *fixed, '--physical-fixture', '--out', fixture)
        self.clean_cache(fixture)
        checked = self.result(fixture.name, lambda z: z.get('stage') ==
                              'actual-registered-family-full-physical-fixture')
        if checked['metric'] != METRIC:
            raise ValueError('the fixed solver fixture selected a different metric')
        previous = None
        latest_accepted = None
        latest_physical = None
        for ilevel,(spans,modes,degree,radial,angles,phases,steps) in enumerate(self.grids):
            self.refresh()
            out = fields / ('fixed-03bc-' + str(spans))
            basis = ['--spans', spans, '--modes', modes, '--time-degree', degree]
            warm = ['--warm', previous] if previous is not None else []
            run(out.name, solve, *fixed, *basis, *warm, '--out', out, '--radial', radial,
                '--angles', angles, '--phases', phases, '--steps', steps)
            terminal = self.result(out.name, lambda z: z.get('stage') ==
                                   'complete-registered-family-spacetime-terminal')
            previous = out / 'field.npz'
            with np.load(previous, allow_pickle=False) as z:
                if (str(z['metric'].item()) != METRIC or
                    str(z['parent_archive'].item()) != REPLAY.P.B.digest(discovery) or
                    REPLAY.P.B.digest(previous) != terminal['archive']):
                    raise ValueError('fixed result has a different parent, target, or archive')
            self.clean_cache(out)
            # Both the unmodified seed and every terminal level get a genuinely new
            # radial/angle/time observer with the intrinsic branch debt recorded.
            def observe(label, archive):
                target = fields / label
                run(label, solve, *fixed, *basis, '--out', target, '--radial', radial + 3,
                    '--angles', angles + 12, '--phases', phases + 2,
                    '--component-coorientation', '--observe', archive)
                self.clean_cache(target)
            if ilevel == 0:
                observe('observe-original-R453-coorientation', out / 'field-0.npz')
            observe('observe-' + out.name, previous)
            if terminal['accepted'] == 0:
                continue
            latest_accepted = previous
            run('whole-gram-' + out.name, '3f95_r262_fixed_waist_gram.py', *physical,
                '--fixed', previous, '--expected-metric', METRIC, '--rad', 256,
                '--angles', 576, '--nt', 48, '--arc', 16000, '--levels', 5, '--goal', '.00389')
            gram = self.result('whole-gram-' + out.name, lambda z: 'whole_operator_upper' in z
                               and z.get('all_charts') is True and z.get('all_phases') is True)
            if gram['archive'] != terminal['archive'] or gram['fixed_metric'] != METRIC:
                raise ValueError('continuous comparison has a different archive or fixed metric')
            latest_physical = gram['physical']
            print(json.dumps(dict(stage='complete-fixed-R453-field-comparison',
                fixed_metric=METRIC, spans=spans, accepted=terminal['accepted'],
                full_position=gram['physical'], field_archive=terminal['archive'],
                upper=gram['whole_operator_upper'], lower=gram['point_lower'],
                original_R453_point_lower='0.0039060547805734',
                strict_below_original=Fraction(gram['whole_operator_upper']) < Fraction('0.0039060547805734')),
                allow_nan=False), flush=True)
        if latest_accepted is None:
            print(json.dumps(dict(stage='three-nested-fixed-R453-spaces-no-accepted-correction',
                                  fixed_metric=METRIC)), flush=True)
            return
        # These consumers rebind and assemble both physical archives independently.
        # A tighter own-diameter or an unfinished tube remains visible in the logs.
        mark_label = 'final-fixed-R453-marks'
        run(mark_label, '3f95_r262_fixed_waist_marks.py', *physical, '--fixed', latest_accepted,
            '--expected-metric', METRIC)
        marks = self.result(mark_label, lambda z: z.get('stage') == 'two-archive-fixed-complete-marked-chords')
        if marks['physical'] != latest_physical or marks['fixed_metric'] != METRIC:
            raise ValueError('marker and Gram consumers bound different complete physical inputs')
        radius=self.tube_radius(physical,latest_accepted,run)
        incomplete = []
        for part in ('material', 'diameter', 'tube'):
            label = 'final-fixed-R453-' + part
            try:
                run(label, '3f95_r262_fixed_waist_certify.py', *physical, '--fixed',
                    latest_accepted, '--part', part, '--cap', '3.67', '--radius', radius,
                    '--rad', 1000, '--angles', 192, '--time', 4, '--arc', 16000, '--levels', 5)
            except RuntimeError:
                stages = {'diameter': 'actual-complete-fixed-initial-diameter',
                          'tube': 'actual-complete-fixed-normal-tube'}
                if self.failure or part not in stages:
                    raise
                row = self.result(label, lambda z: z.get('stage') == stages[part])
                measure = row['measurement']
                proved = (measure['complete'] if part == 'diameter' else
                          measure['all_six_charts'] and measure['complete_time'])
                if proved:
                    raise
                incomplete.append(part)
        if 'tube' not in incomplete:
            tube = self.result('final-fixed-R453-tube',
                lambda z: z.get('stage') == 'actual-complete-fixed-normal-tube')['measurement']
            if (tube['physical'] != latest_physical or tube['metric'] != METRIC or
                not tube['all_six_charts'] or not tube['complete_time']):
                raise ValueError('normal-tube and marker consumers bound different complete physical inputs')
            print(json.dumps(dict(stage='actual-fixed-R453-endpoint-image-motion',
                physical=latest_physical, fixed_metric=METRIC, full_embedding=True,
                positive_delta_E=marks['positive_delta_E_if_own_endpoints_embedded'])), flush=True)
            if not marks['positive_delta_E_if_own_endpoints_embedded']:
                incomplete.append('marked endpoint chord separation')
        if incomplete:
            raise ArithmeticError(('complete geometry has unresolved parts', incomplete))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    job = Run(args.source, args.out)
    try:
        job.main()
    finally:
        job.stop.set()
