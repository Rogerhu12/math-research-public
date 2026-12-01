"""Actual full normal solves, with fixed operands and literal rule refreshes.

Only source and bounded observations are published. Fields, factors, arrays,
and complete certificates remain local to the numerical execution.
"""
import argparse
from collections import deque
import datetime
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import threading


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


B = module('3f95_root_rolled_curvature_run')
ORIGINAL = '8f8b860e7158eb6816fb7bb905f89090819f41d4'
SESSION = 'Astra-visible-flex-3f95e8ce-20261129'


class Run(B.Run):
    def identities(self):
        paths = ((self.pub, 'README.md'), (self.pub, B.TOPIC+'/README.md'),
                 (self.priv, 'README.md'))
        got = [self.git(repo, 'rev-parse', 'origin/main:'+path).stdout.strip()
               for repo, path in paths]
        pub = self.git(self.pub, 'rev-parse', 'origin/main').stdout.strip()
        priv = self.git(self.priv, 'rev-parse', 'origin/main').stdout.strip()
        if tuple(got) != B.RULES:
            for (repo, _), before, after in zip(paths, B.RULES, got, strict=True):
                if before != after:
                    print(self.git(repo, 'diff', before, after).stdout, flush=True)
            B.emit('changed-author-rules-stop-own-child', public=pub, private=priv,
                   readme_blobs=got)
            raise RuntimeError('author rules changed; read differences before continuing')
        queue = self.git(self.priv, 'show', 'origin/main:QUEUE.md').stdout
        own = [line for line in queue.splitlines() if 'visible-flexible-closed-surface' in line]
        if len(own) != 1 or SESSION not in own[0] or '进行中' not in own[0]:
            raise RuntimeError('own queue status requires review; other private rows withheld')
        return pub, priv, got

    def handoff(self):
        pub, priv, got = self.identities()
        now = datetime.datetime.now(datetime.timezone.utc)
        line = ('最新规则核对：'+now.strftime('%Y-%m-%d %H:%M UTC')+
                '，公开完整直接解runner实际公pull/rebase '+pub+'；私成功pull '+priv+
                '。三README无差异，本题QUEUE仍本会话进行中；run'+self.run_id+'。')
        path = self.pub/B.TOPIC/'HANDOFF.md'
        original = path.read_text()
        text, count = re.subn(r'^最新规则核对：[^\n]*', line, original, flags=re.M)
        if count != 1:
            raise RuntimeError('single latest rule record required')
        text = re.sub(r'下一≤[0-9:]+ UTC', '下一≤'+
                      (now+datetime.timedelta(minutes=50)).strftime('%H:%M')+' UTC', text)
        if len(text.encode()) >= 10000:
            raise RuntimeError('handoff requires actual compaction')
        pending = path.with_suffix('.pending')
        pending.write_text(text)
        pending.replace(path)
        B.emit('actual-literal-dual-pull-read', utc=now.isoformat(), public=pub,
               private=priv, readme_blobs=got, own_queue='verified',
               private_output='captured')
        return B.TOPIC+'/HANDOFF.md'

    def publish(self, title, summary):
        with self.lock:
            self.sequence += 1
            name = ('notes/2026-12-01-3f95-complete-direct-run-'+self.run_id+'-'+
                    str(self.sequence).zfill(3)+'.md')
            text = '# '+title+'\n\nActual run '+self.run_id+', frozen source '+os.environ['GITHUB_SHA']+'.\n\n'
            text += ('Finite observations and linear KKT tolerance are not a continuous '
                     'nonlinear metric or geometry certificate.\n\n')
            text += '```json\n'+json.dumps(summary, indent=2, ensure_ascii=False)+'\n```\n'
            if len(text.encode()) > 45000:
                raise RuntimeError('bounded result unexpectedly large')
            path = self.pub/B.TOPIC/name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
            self.commit([B.TOPIC+'/'+name], title)

    @staticmethod
    def point_summary(row):
        observations = []
        for value in row['observations']:
            phases = value['phases']
            observations.append(dict(chart=value['chart'], x=value['x'], u=value['u'],
                reference_K=value['reference_K'], curved_wall=value.get('curved_wall', False),
                first=phases[0], last=phases[-1],
                minimum_determinant=min(x['det_II_num'] for x in phases),
                maximum_determinant=max(x['det_II_num'] for x in phases)))
        return dict(field=row['field'], physical=row['physical'], metric=row['metric'],
                    observations=observations, directed=False, whole_continuous_proof=False)

    def execute(self, label, argv, report=True):
        if self.failure:
            raise RuntimeError(self.failure)
        B.emit('begin-actual-scientific-command', name=label, arguments=argv)
        logfile = self.directory/(label+'.log')
        selected, tail, last_linear = [], deque(maxlen=6), None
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
                stage = row.get('stage', '')
                if stage == 'actual-literal-complete-periodic-normal-direction':
                    last_linear = row
                if stage == 'actual-compatible-parent-oriented-points':
                    self.publish('Actual oriented-form observation in '+label, self.point_summary(row))
                if stage == 'accepted-complete-compatible-rich-spacetime-step':
                    self.publish('Actual complete direct step '+str(row['step'])+' in '+label,
                                 dict(row, actual_linear_solve=last_linear))
                if stage in ('complete-compatible-rich-spacetime-terminal',
                             'independent-complete-compatible-rich-spacetime-field',
                             'actual-complete-periodic-normal-physical-fixture',
                             'literal-compatible-material-physical-fixture',
                             'actual-moving-frame-parent', 'literal-compatible-rich-complete-source'):
                    selected.append(row)
        code = p.wait()
        self.child = None
        if report:
            self.publish('Actual scientific stage '+label, dict(returncode=code,
                         records=selected[-5:], tail=list(tail), log_sha256=B.digest(logfile)))
        if self.failure:
            raise RuntimeError(self.failure)
        if code:
            raise RuntimeError('actual scientific command failed: '+label+' status '+str(code))

    def original_sources(self):
        self.git(self.pub, 'fetch', '--quiet', '--depth=1', 'origin', ORIGINAL)
        archive = self.directory/'original-source.tar'
        self.git(self.pub, 'archive', '--format=tar', '--output='+str(archive),
                 ORIGINAL, B.TOPIC+'/scripts')
        directory = self.directory/'original-source'
        directory.mkdir(exist_ok=True)
        with tarfile.open(archive) as source:
            source.extractall(directory, filter='data')
        archive.unlink()
        return directory/B.TOPIC/'scripts'

    def main(self):
        self.clone(self.pub, 'https://github.com/Rogerhu12/math-research-public.git')
        self.clone(self.priv, 'https://github.com/Rogerhu12/math-research.git')
        self.refresh()
        threading.Thread(target=self.watch, daemon=True).start()
        S, D, py = self.source, self.directory/'fields', self.python
        D.mkdir(exist_ok=True)
        command = lambda name, *args: [py, '-u', str(S/name), *map(str, args)]
        original = self.original_sources()
        self.execute('literal-position-prefix', command('3f95_strong_waist_r410_position_prefix.py',
                     '--source', original, '--work', D/'prefix'))
        parent, reference = D/'prefix/frame2/field.npz', D/'prefix/richdesign/field.npz'
        self.execute('literal-native128', command('3f95_strong_waist_r410_modal_gauss_newton.py',
                     parent, reference, D/'native128', '--spans', 128, '--degree', 67,
                     '--angles-sector', 73, '--direct', '--damping', 1e-8,
                     '--powers', 2, 12, 32, '--steps', 6))
        parent = D/'native128/field.npz'
        self.execute('compatible64', command('3f95_strong_waist_rich_revolution_positions.py',
                     parent, reference, D/'rot64', '--spans', 64, '--degree', 37,
                     '--angles', 67, '--steps', 8))
        self.execute('compatible128', command('3f95_strong_waist_rich_revolution_positions.py',
                     parent, reference, D/'rot128', '--warm', D/'rot64/field.npz',
                     '--spans', 128, '--degree', 55, '--angles', 113, '--steps', 4))
        self.execute('compatible-material', command('3f95_strong_waist_rich_material_tangent_contacts.py',
                     parent, reference, D/'rot128/field.npz', D/'material128',
                     '--sites', 80, '--angles', 131, '--steps', 8))
        overlay = D/'material128/field.npz'
        self.execute('literal-family', command('3f95_strong_waist_rich_revolution_family.py',
                     parent, reference, overlay, '--grid', 75, 167, 5))
        common = ['--parent', parent, '--reference', reference, '--overlay', overlay]
        self.publish('Actual fixed complete problem operands', dict(
                     parent=self.field(parent), reference=self.field(reference), overlay=self.field(overlay),
                     inherits_registered_53d=False, source_ancestor=ORIGINAL))
        for name in ('3f95_root_compatible_material_fixture.py',
                     '3f95_root_complete_periodic_normal_fixture.py'):
            self.execute(Path(name).stem, command(name, *common, '--out', D/Path(name).stem))
        solve = '3f95_root_compatible_direct_spacetime.py'
        common += ['--material-floor', .1851, '--material-headroom', .00003]
        previous = None
        levels = ((24, 13, 3, 26, 137, 9, 6), (48, 17, 4, 32, 173, 11, 6),
                  (96, 21, 5, 38, 211, 13, 4))
        for spans, modes, degree, radial, angles, phases, steps in levels:
            self.refresh()
            output = D/('complete'+str(spans))
            basis = ['--spans', spans, '--modes', modes, '--time-degree', degree]
            warm = [] if previous is None else ['--warm', previous]
            self.execute('complete-direct'+str(spans), command(solve, *common, *basis, *warm,
                         '--out', output, '--radial', radial, '--angles', angles,
                         '--phases', phases, '--steps', steps))
            previous = output/'field.npz'
            self.publish('Actual complete direct field '+str(spans), self.field(previous))
            cache = output/'local-linear-cache'
            if cache.exists():
                shutil.rmtree(cache)
            for field in sorted(output.glob('field-[0-9]*.npz')):
                observe = D/('observe'+str(spans)+'-'+field.stem)
                self.execute(observe.name, command(solve, *common, *basis, '--out', observe,
                             '--radial', radial+5, '--angles', angles+16,
                             '--phases', phases+3, '--observe', field))
                cache = observe/'local-linear-cache'
                if cache.exists():
                    shutil.rmtree(cache)
        self.publish('Actual complete direct continuation finished',
                     dict(field=self.field(previous), fixed_operands=True,
                          exact_solution_convergence_certified=False, whole_continuous_proof=False))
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
