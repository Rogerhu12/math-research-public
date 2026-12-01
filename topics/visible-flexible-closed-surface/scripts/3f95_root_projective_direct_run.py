"""Rebuild an actual four-stage fixed metric, then solve the complete family.

All generated fields and matrices stay on this standard runner. Only sources,
commands, hashes and bounded finite observations are committed. A regenerated
metric is identified by its actual bytes; no registered 53d proof is inherited.
"""
import argparse
from collections import deque
import gc
import json
import os
from pathlib import Path
import shutil
import subprocess
import threading

from importlib.util import spec_from_file_location, module_from_spec


def module(name):
    spec = spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    value = module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


D = module('3f95_root_complete_direct_run')
B = D.B


class Run(D.Run):
    def publish(self, title, summary):
        with self.lock:
            self.sequence += 1
            name = ('notes/2026-12-01-3f95-projective-direct-run-'+self.run_id+'-'+
                    str(self.sequence).zfill(3)+'.md')
            text = '# '+title+'\n\nActual run '+self.run_id+', frozen source '+os.environ['GITHUB_SHA']+'.\n\n'
            text += ('Finite observations and linear solves do not certify the full '
                     'continuous Gram error, positive-curvature branch or normal tube.\n\n')
            text += chr(96)*3+'json\n'+json.dumps(summary, indent=2, ensure_ascii=False)+'\n'+chr(96)*3+'\n'
            if len(text.encode()) > 45000:
                raise RuntimeError('bounded observation unexpectedly large')
            path = self.pub/B.TOPIC/name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
            self.commit([B.TOPIC+'/'+name], title)

    def execute(self, label, argv, report=True):
        if self.failure:
            raise RuntimeError(self.failure)
        B.emit('begin-actual-scientific-command', name=label, arguments=argv)
        logfile = self.directory/(label+'.log')
        selected, tail, last_linear = deque(maxlen=5), deque(maxlen=5), None
        env = dict(os.environ)
        for name in ('MR_TOKEN', 'PUBLIC_WRITE_TOKEN'):
            env.pop(name, None)
        p = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             text=True, bufsize=1, start_new_session=True, env=env)
        self.child = p
        with logfile.open('w') as log:
            for line in p.stdout:
                print(line, end='', flush=True)
                log.write(line)
                log.flush()
                tail.append(line.strip()[:1800])
                try:
                    row = json.loads(line)
                except (ValueError, json.JSONDecodeError):
                    continue
                if not isinstance(row, dict):
                    continue
                stage = str(row.get('stage', ''))
                if stage == 'actual-literal-complete-periodic-normal-direction':
                    last_linear = row
                if stage in ('accepted-complete-registered-family-spacetime-step',
                             'accepted-complete-feasibility-restoration-step'):
                    title = 'Actual feasibility restoration step ' if 'restoration' in stage else 'Actual full family step '
                    self.publish(title+str(row['step'])+' in '+label,
                        dict(row, actual_linear_solve=last_linear,
                             linear_role='full Newton normal solve before contact pricing'))
                if (stage in ('complete-registered-family-spacetime-terminal',
                              'independent-complete-registered-family-spacetime-field',
                              'independent-complete-feasibility-restoration-field',
                              'actual-registered-family-zero-complete-fixture',
                              'actual-registered-family-full-physical-fixture',
                              'literal-registered-complete-family-source',
                              'actual-periodic-refinement',
                              'actual-rolled-periodic-refinement')
                    or stage.endswith('-terminal') or stage.startswith('actual-D2-')
                    or ('coefficientSHA' in row and 'columns' in row) or 'holdout' in row
                    or ('physical' in row and 'identity' in row)):
                    selected.append(row)
        code = p.wait()
        self.child = None
        if report:
            self.publish('Actual scientific stage '+label, dict(returncode=code,
                records=list(selected), tail=list(tail), log_sha256=B.digest(logfile)))
        if self.failure:
            raise RuntimeError(self.failure)
        if code:
            raise RuntimeError('actual scientific command failed: '+label+' status '+str(code))

    def original_prefix(self, original, work):
        producers = module('3f95_r262_waist_material_archives')
        if producers.SCIENCE != D.ORIGINAL:
            raise ValueError('different original source ancestor')
        work.mkdir(parents=True, exist_ok=True)
        preceding = []
        for index, entry in enumerate(producers.PRODUCERS[:4]):
            script, *args = entry.split()
            args = [str(work/a[1:]) if a.startswith('@') else a for a in args]
            output = Path(args[args.index('--out')+1])/'field.npz'
            self.execute('original-four-prefix-'+str(index),
                         [self.python, '-u', str(original/script), *args])
            identity = self.field(output)
            self.publish('Actual four-stage prefix field '+str(index),
                dict(index=index, arguments=args, ancestor=D.ORIGINAL,
                     producer_source=B.digest(original/script), field=identity,
                     preceding_archives=preceding.copy(),
                     inherits_registered_53d=False))
            preceding.append(identity['archive'])
        return work/'waist-new-fixed/field.npz', work/'waist-design/field.npz'

    @staticmethod
    def clean_cache(output):
        cache = output/'local-linear-cache'
        if cache.exists():
            shutil.rmtree(cache)

    def main(self):
        self.clone(self.pub, 'https://github.com/Rogerhu12/math-research-public.git')
        self.clone(self.priv, 'https://github.com/Rogerhu12/math-research.git')
        self.refresh()
        threading.Thread(target=self.watch, daemon=True).start()
        source, fields = self.source, self.directory/'fields'
        fields.mkdir(exist_ok=True)
        command = lambda name, *args: [self.python, '-u', str(source/name), *map(str, args)]
        original = self.original_sources()
        parent, reference = self.original_prefix(original, fields/'prefix')
        native = '3f95_strong_waist_r410_modal_gauss_newton.py'
        # This explicit fresh recipe is not asserted to reproduce c493 bytewise.
        stages = ((64, 25, 35, 5, 100, False),
                  (128, 43, 55, 7, 220, False),
                  (128, 49, 67, 10, 220, True))
        for index, (spans, degree, angles, steps, iterations, direct) in enumerate(stages):
            output = fields/('native-'+str(index))
            extra = ['--direct', '--damping', 1e-8] if direct else ['--damping', 2e-5]
            self.execute('native-fixed-'+str(index), command(native, parent, reference, output,
                '--spans', spans, '--degree', degree, '--angles-sector', angles,
                '--steps', steps, '--iterations', iterations,
                '--powers', 2, 12, 32, *extra))
            parent = output/'field.npz'
            self.publish('Actual native field '+str(index), self.field(parent))
        self.refresh()
        revolution = '3f95_strong_waist_rich_revolution_positions.py'
        self.execute('rotational64', command(revolution, parent, reference, fields/'rot64',
            '--spans', 64, '--degree', 37, '--angles', 67, '--steps', 8))
        self.execute('rotational128', command(revolution, parent, reference, fields/'rot128',
            '--warm', fields/'rot64/field.npz', '--spans', 128, '--degree', 55,
            '--angles', 113, '--steps', 4))
        self.execute('actual-material-contacts', command(
            '3f95_strong_waist_rich_material_tangent_contacts.py',
            parent, reference, fields/'rot128/field.npz', fields/'material128',
            '--sites', 80, '--angles', 131, '--steps', 8))
        overlay = fields/'material128/field.npz'
        self.execute('actual-world-height', command('3f95_strong_waist_rich_polar_graph_cone.py',
            parent, reference, overlay, fields/'height'))
        height = fields/'height/field.npz'
        (fields/'ray').mkdir(exist_ok=True)
        ray = fields/'ray/field.npz'
        factory_name = '3f95_strong_waist_rich_projective_graph_family'
        self.execute('actual-world-ray', command(factory_name+'.py',
            parent, reference, overlay, height, ray))
        inputs = [parent, reference, overlay, height, ray]
        family = module(factory_name).load_family(*inputs)
        metric, physical = family.original.metric_id, family.physical
        self.publish('Actual five fixed operands for the complete world family',
            dict(inputs=[self.field(path) for path in inputs],
                 metric=metric, physical=physical, physical_identity=family.identity,
                 factory_source=B.digest(source/(factory_name+'.py')),
                 same_registered_53d=(metric ==
                   '53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d'),
                 inherited_metric_or_geometry_certificate=False))
        del family
        gc.collect()
        solve = '3f95_root_registered_family_spacetime.py'
        common = ['--parent', parent, '--reference', reference,
                  '--family-factory', source/(factory_name+'.py'),
                  '--family-inputs', *inputs, '--coorientation',
                  '--material-floor', .1851, '--material-headroom', .00003]
        fixture = fields/'actual-physical-fixture'
        self.execute('actual-registered-physical-fixture', command(solve, *common,
            '--physical-fixture', '--out', fixture))
        self.clean_cache(fixture)
        previous = None
        levels = ((24, 13, 3, 26, 137, 9, 6),
                  (48, 17, 4, 32, 173, 11, 6),
                  (96, 21, 5, 38, 211, 13, 4))
        for spans, modes, degree, radial, angles, phases, steps in levels:
            self.refresh()
            output = fields/('complete'+str(spans))
            basis = ['--spans', spans, '--modes', modes, '--time-degree', degree]
            warm = [] if previous is None else ['--warm', previous]
            self.execute('complete-family'+str(spans), command(solve, *common, *basis, *warm,
                '--out', output, '--radial', radial, '--angles', angles,
                '--phases', phases, '--steps', steps))
            previous = output/'field.npz'
            self.publish('Actual complete family field '+str(spans),
                dict(field=self.field(previous), metric=metric, physical_parent=physical,
                     whole_continuous_proof=False))
            self.clean_cache(output)
            for field in sorted(output.glob('field-[0-9]*.npz')):
                observe = fields/('observe'+str(spans)+'-'+field.stem)
                self.execute(observe.name, command(solve, *common, *basis,
                    '--out', observe, '--radial', radial+5,
                    '--angles', angles+16, '--phases', phases+3, '--observe', field))
                self.clean_cache(observe)
        self.publish('Actual registered world-family continuation finished',
            dict(field=self.field(previous), metric=metric, physical_parent=physical,
                 fixed_operands=True, exact_solution_convergence_certified=False,
                 whole_continuous_proof=False))
        self.stop.set()


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    options = parser.parse_args()
    run = Run(options.source, options.out)
    try:
        run.main()
    finally:
        run.stop.set()
