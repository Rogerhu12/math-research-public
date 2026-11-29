#!/usr/bin/env python3
"""Run the same-field R249/R253 geometry and R252 whole-metric verifiers.

Use with an actual four-stage G12 result. R252 tests 1e-6 on this field.
R262's historical 2e-9 bound remains a distinct field-specific result.
"""
import argparse
from fractions import Fraction
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scripts', type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument('--work', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--field-dir', type=Path)
    args=parser.parse_args()
    s,w,o=args.scripts.resolve(),args.work.resolve(),args.out.resolve()
    d=(args.field_dir or w/'h2-c2-m48-g12-04r1').resolve()
    o.mkdir(parents=True,exist_ok=True)
    def run(name,*params):
        target=Path(params[-1])
        if not target.exists():
            print('START',name,target,flush=True)
            subprocess.run([sys.executable,str(s/name),*map(str,params)],check=True)
    common=['--scripts',s,'--data',w/'m12-prefix-data.npz.gz']
    actual=common+['--grid',d/'grid.json','--field',d/'result.json.field.npz','--result',d/'result.json']
    fsha,gsha=sha(d/'result.json.field.npz'),sha(d/'grid.json')
    if fsha!=read(d/'result.json')['field_sha256'] or gsha!=read(d/'result.json')['grid_sha256']:
        raise ValueError('Field or grid does not match the solver result')
    run('6a65-m12-entire-half-continuous-correction-bounds.py',*actual,'--out',o/'correction.json')
    run('6a65-m12-original-common-cut-prefix-source-bounds.py',*common,'--tail-report',
        d/'exact-tail-queries.json','--tail-cache',d/'exact-tail-queries.json.npz','--out',o/'source.json')
    bounds=actual+['--correction-bounds',o/'correction.json']
    geo=bounds+['--source-bounds',o/'source.json']
    run('2ecf-m12-local-material-two-jet-budget.py',*geo,'--angular-cells',128,
        '--taylor-degree',8,'--max-radial-depth',0,'--quick-first','.000002','--quick-second','.05',
        '--out',o/'material.json')
    run('2ecf-m12-regional-source-normal-geometry.py',*geo,'--two-jet-report',o/'material.json',
        '--out',o/'geometry.json')
    geometry=read(o/'geometry.json')
    if geometry['field_sha256']!=fsha or geometry['grid_sha256']!=gsha:
        raise ValueError('Wrong geometry field')
    print('GEOMETRY',json.dumps({'field':fsha,'whole_geometry_conditions':geometry['whole_geometry_conditions'],
        'quantities':geometry['rational_quantities']}),flush=True)
    # SHA refers to the compressed bytes. The reader chooses gzip by suffix.
    primitive=o/'m12-primitive.json.gz'
    expected='28577da04035f91bcd5dc310094d5844347cbeb78d6213dcba0232b62acf56e9'
    if not primitive.exists():
        spec=importlib.util.spec_from_file_location('original_r262_recovery',s/'2ecf-r262-four-field-reconstruction.py')
        loader=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(loader)
        loader.fetch_blob('24aefcd94bbedb908a345d2a46ac1422b57706ab',1724765,expected,primitive)
    if sha(primitive)!=expected:
        raise ValueError('Wrong original compressed primitive')
    with gzip.open(primitive,'rt') as data:
        json.load(data)
    run('2ecf-m12-tail-cross-gram-local-certificate.py',*bounds,'--query-report',d/'exact-tail-queries.json',
        '--primitive',primitive,'--full-surface','--max-radial-depth',7,'--target','.000001',
        '--angular-cells',128,'--taylor-degree',8,'--phase-degree',18,'--out',o/'cross.json')
    metric=read(o/'cross.json')
    if (metric['field_sha256']!=fsha or metric['grid_sha256']!=gsha or not metric['full_surface_certificate'] or
            not metric['covers_complete_moving_half_and_fixed_cuffs_caps_by_original_identity']):
        raise ValueError('Incomplete whole-field enclosure')
    upper=Fraction(metric['relative_metric_upper']['upper_exact'])
    summary={'field_sha256':fsha,'grid_sha256':gsha,'continuous_Gram_upper_exact':str(upper),
        'at_most_1e_6':upper<=Fraction(1,10**6),'at_most_2e_9':upper<=Fraction(1,500000000),
        'all_phase_geometry':geometry['whole_geometry_conditions'],
        'checksums':{f:sha(o/f) for f in ['correction.json','source.json','material.json','geometry.json','cross.json']}}
    (o/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('FULL_METRIC',json.dumps(summary),flush=True)


if __name__=='__main__':
    main()

