"""Regenerate one finite complete field and check its own complementary cover."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import threading

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('retained_run', HERE/'3f95_r262_d2_margin_prefix_run.py')
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
B = M.B
BAND = '9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e'


class Run(M.Run):
    def refresh(self):
        with self.lock:
            self.pull_public()
            self.git(self.priv, 'pull', '--quiet', '--rebase', 'origin', 'main')
            pub, priv, rules = self.identities()
            B.emit('actual-literal-dual-pull-read', public=pub, private=priv, readme_blobs=rules,
                   own_queue='verified', private_output='captured')

    def main(self):
        self.clone(self.pub, 'https://github.com/Rogerhu12/math-research-public.git')
        self.clone(self.priv, 'https://github.com/Rogerhu12/math-research.git')
        self.refresh()
        threading.Thread(target=self.watch, daemon=True).start()
        self.execute('physical-closed-positions-and-directed-coverage',
                     [sys.executable, '-u', str(self.source / Path(__file__).name),
                      '--science', str(self.source), '--out', str(self.directory/'proof')], report=False)


def science(source, out):
    out.mkdir(parents=True, exist_ok=True)
    band, patch = out/'band', out/'patch'
    subprocess.run(['node', str(source/'3f95_r262_d2_portable_margin_prefix.cjs'), str(band)], check=True)
    header = json.loads((band/'identity.json').read_text())
    if B.digest(band/'pva.f64le') != BAND or header['sha256'] != BAND:
        raise RuntimeError('the retained physical band did not replay')
    subprocess.run(['node', '--max-old-space-size=5500',
                    str(source/'3f95_short_waist_d2_prefix_closed_production.cjs'),
                    str(band), str(patch)], check=True)
    replay = json.loads((patch/'replay.json').read_text())
    ident = json.loads((patch/'identity.json').read_text())
    field = B.digest(patch/'pva.f64le')
    controls = B.digest(patch/'controls.f64le')
    if not (ident['root_prefix'] == replay['original_band'] == BAND and
            controls == ident['source_controls'] == replay['controls'] == replay['stages'][-1]['field'] and
            field == ident['sha256'] == replay['finite_field']):
        raise RuntimeError('the fitted and finite physical field identities disagree')
    parent = BAND
    for stage in replay['stages']:
        if stage['parent'] != parent:
            raise RuntimeError('unmatched physical ancestry')
        parent = stage['field']
    prev = None
    cover = source/'3f95_short_waist_d2_prefix_finite_cover.py'
    for i,(angles,split,depth) in enumerate([(2048,4,0),(4096,3,1),(8192,2,2),(16384,2,2),(24576,2,2)]):
        report = out/f'coverage-{i}.json'
        argv = [sys.executable, '-u', str(cover), str(patch), str(band), str(report),
                '--expected', field, '--expected-band', BAND, '--angles', str(angles),
                '--split', str(split), '--depth', str(depth), '--goal', '3/25']
        if prev is not None:
            argv.extend(['--resume',str(prev)])
        cmd = subprocess.run(argv)
        if cmd.returncode not in (0,1) or not report.is_file():
            raise RuntimeError(f'level {i} did not write its stated frontier')
        row = json.loads(report.read_text())
        if ([row['field'],row['band']] != [field,BAND] or
                row['parent_receipt'] != (B.digest(prev) if prev is not None else None) or
                bool(row['pending']) != bool(cmd.returncode)):
            raise RuntimeError(f'level {i} frontier check failed')
        B.emit('closed-complement-directed-partition', level=i,field=field,controls=controls,
               receipt=B.digest(report),paid=row['paid'],total=row['total'],outstanding=len(row['pending']),
               accepted=[st['accepted'] for st in replay['stages']],extrema=row['extrema'],
               material_lower=row['material_lower'],marked_chord=row['marked_chord'],
               sample_pending=row['pending'][:3],tube=row['r'],diameter_budget=row['diameter_budget'])
        if not row['pending']:
            if row['paid'] != row['total']:
                raise RuntimeError('incomplete terminal partition')
            return 0
        prev = report
    return 1


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--science',type=Path)
    p.add_argument('--source',type=Path)
    p.add_argument('--out',required=True,type=Path)
    o=p.parse_args()
    if o.science is not None:
        raise SystemExit(science(o.science,o.out))
    job=Run(o.source,o.out)
    try:
        job.main()
    finally:
        job.stop.set()
