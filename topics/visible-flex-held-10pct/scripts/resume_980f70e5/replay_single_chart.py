"""Rebuild the matched finite cap and shoulder and rerun their continuous fixed-reference metric certificates."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np


def sha(file):
    with file.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('trial','tensor','field','geometry','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--shape',action='store_true')
    parser.add_argument('--recompute-center',action='store_true')
    args=parser.parse_args()
    scripts=args.scripts.resolve();code=Path(__file__).resolve().parent
    pub=scripts/'resume_980f70e5';par=pub/'parameters'
    frozen=code/'parameters/keep-single-chart'
    out=args.out.resolve();out.mkdir(parents=True,exist_ok=True)
    paths=[code,pub,scripts,scripts/'resume_a1252693/geometry',scripts/'resume_a1252693/twofold',
           scripts/'resume_605683e0/regular_prefix',scripts/'resume_closed']
    env={**os.environ,'PYTHONPATH':os.pathsep.join(map(str,paths)),'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    def run(name,*options):
        path=code/(name+'.py')
        if not path.exists():path=pub/path.name
        subprocess.run([sys.executable,path,*map(str,options)],env=env,check=True)
    ctrl=json.loads((frozen/'metric-controls-16.json').read_bytes())
    assert ctrl['cap'] is None and ctrl['shoulder'] is None and not ctrl['vertical']
    arr=lambda v:np.array([float.fromhex(x) for x in v],dtype='<f8')
    incumbent=out/'fitted-16.npz'
    np.savez_compressed(incumbent,coefficients=np.stack([arr(row) for row in ctrl['coefficients']]),
                        cap_amplitudes=arr(ctrl['amplitudes']),knots=arr(ctrl['knots']),
                        radial_degree=ctrl['radial_degree'],angular_modes=ctrl['angular_modes'],
                        vertical=False,max_original_grid=ctrl['training_max'],shoulder_band=ctrl['band'],
                        cap_source='',shoulder_source='')
    assert sha(incumbent)==ctrl['optimizer_npz']=='986bc8803d303be785a579e0439061222b122e4aad361da6a0ad0a3e8fc7ccd7'
    assert sha(args.trial)=='fe2622bd01ed7e75a6eb051aaa1a71ad8a4765c4bf3a4486a557c7a95d20f1f2'
    common=['--trial',args.trial,'--field',args.field,'--geometry',args.geometry]
    run('refine_coupled_shoulder',*common,'--tensor',args.tensor,'--parameter',par/'keep-closed-band/full-band-parameters.json',
        '--out',out/'nonlinear-shoulder.json')
    sh=out/'refined-shoulder-16.npz';cap=out/'refined-cap-16.npz'
    run('apply_tensor_spline','--tensor',out/'nonlinear-shoulder.npz','--controls',incumbent,'--out',sh.with_suffix('.json'))
    run('refine_coupled_cap',*common,'--original',args.tensor,'--shoulder',sh,'--out',cap.with_suffix('.json'))
    assert sha(sh)=='c434b3847df3e85efb1a36351c296c80722e58f62e8da78f21e72754f36dce83'
    assert sha(cap)=='3fc5c41a5bb9053d5ccf4bb1ca44fcfd9b2568bbbc97904824042d966a7d614c'
    expected=json.loads((frozen/'sources.json').read_bytes())['receipts']
    expected.update(json.loads((frozen/'complete-sources.json').read_bytes())['receipts'])
    center=out/'center/center-binding.json'
    if args.recompute_center or not center.exists():
        run('partition_shoulder_metric','--data',sh,'--work',out/'center','--stage','center')
    assert sha(center)==expected['refined-shoulder-center.json']
    run('refined_shoulder_certificate','--tensor',sh,'--original',args.tensor,'--physical',par/'keep-shoulder/physical.json',
        '--center',center,'--quarter',384,'--out',out/'refined-shoulder-proof.json')
    run('refined_cap_certificate','--cap',cap,'--shoulder',sh,'--field',args.field,'--geometry',args.geometry,
        '--deep',par/'keep-cap/continuous.json','--out',out/'refined-cap-proof.json')
    for name in ['refined-cap-proof.json','refined-shoulder-proof.json']:
        assert sha(out/name)==expected[name]
    if args.shape:
        run('refined_cap_geometry','--cap',cap,'--shoulder',sh,'--certificate',out/'refined-cap-proof.json',
            '--out',out/'refined-cap-geometry.json')
        assert sha(out/'refined-cap-geometry.json')==expected['refined-cap-geometry.json']
        run('pad_refined_support','--tensor',sh,'--out',out/'padded-same-16.json')
        subprocess.run([sys.executable,scripts/'tensor_interval_geometry.py','--data',out/'padded-same-16.npz',
                        '--include-center','--angular-quadrant','768','--batch','8','--curvature','3.33',
                        '--support','.3','--diameter','2.997','--witness','0','--out',out/'refined-shoulder-geometry.json'],
                       env=env,check=True)
        run('single_chart_family','--shoulder',sh,'--cap',cap,'--shoulder-metric',out/'refined-shoulder-proof.json',
            '--cap-metric',out/'refined-cap-proof.json','--shoulder-geometry',out/'refined-shoulder-geometry.json',
            '--cap-geometry',out/'refined-cap-geometry.json','--padded',out/'padded-same-16.npz',
            '--fixed-shoulder',par/'keep-shoulder/summary.json','--physical',par/'keep-shoulder/physical.json',
            '--phase',par/'keep-closed-band/material-phase.json','--out',out/'finite-marked-16.json')
        run('refined_spectral_bound','--tensor',sh,'--original',args.tensor,'--physical',par/'keep-shoulder/physical.json',
            '--center',center,'--out',out/'refined-sharp-16.json')
        run('actual_fixed_metric_drop','--prior',args.trial,'--original',args.tensor,'--shoulder',sh,'--cap',cap,
            '--shoulder-bound',out/'refined-sharp-16.json','--cap-bound',out/'refined-cap-proof.json',
            '--marked',out/'finite-marked-16.json','--out',out/'actual-metric-drop.json')
        for name in ('refined-shoulder-geometry.json','finite-marked-16.json','refined-sharp-16.json','actual-metric-drop.json'):
            assert sha(out/name)==expected[name]


if __name__=='__main__':
    main()
