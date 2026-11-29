#!/usr/bin/env python3
"""Continue an actual G12/M48 field by bisecting its measured worst radial span.

This is a new physical knot insertion in the original space with fixed g, M48
and time interval. The old maximum comes from the complete independent G14
sample. The inherited producer keeps the historical radii and all Gram rows.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
import numpy as np


def load(path):
    spec=importlib.util.spec_from_file_location(path.stem,path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parent)
    parser.add_argument('--work',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--bounded-packets',action=argparse.BooleanOptionalAction,default=True,
        help='Recompute repeated exact-value source packets in the same H2 core')
    args=parser.parse_args()
    s,w,o=args.scripts.resolve(),args.work.resolve(),args.out.resolve()
    d=w/'h2-c2-m48-g12-04r1'
    b=w/'h487-base'
    data=w/'m12-prefix-data.npz.gz'
    g,r,f=d/'grid.json',d/'result.json',d/'result.json.field.npz'
    new=o/'grid.json'
    o.mkdir(parents=True,exist_ok=True)
    parent,grid=read(r),read(g)
    if parent['grid_sha256']!=sha(g) or parent['field_sha256']!=sha(f):
        raise ValueError('Incorrect parent field or grid')
    if (grid['order'],grid['gauss'],len(grid['unit_mesh'])-1)!=(48,12,487):
        raise ValueError('Expected the actual M48/G12 h487 problem')
    def run(name,*params):
        subprocess.run([sys.executable,str(s/name),*map(str,params)],check=True)
    c=load(s/'6a65-m12-entire-half-cartesian-bvp.py')
    j=load(s/'6a65-m12-global-common-cut-position-recovered.py')
    bg=load(s/'6a65-m12-original-tail-background.py')
    _,_,_,_,_,chart=c.definition(SimpleNamespace(scripts=s,data=data,
        background_tolerance=grid['background_tolerance']),j,bg)
    mesh=np.asarray(grid['unit_mesh'])
    N=grid['gauss']+2
    z,_=c.quadrature(mesh,N,chart)
    peak=parent['independent_observer_after']
    i=peak['peak_radial_index']
    if len(z)!=(len(mesh)-1)*N or float(z[i]*chart.total)!=parent['independent_peak_material_q']:
        raise ValueError('Peak does not refer to the actual entire G14 observer')
    k=i//N
    region='tail' if z[i]*chart.total>chart.S else 'prefix'
    record={'basis_element':k,'unit_span':mesh[k:k+2].tolist(),'unit_coordinate':float(z[i]),
            'metric_peak':peak['metric_peak'],'peak_radial_index':i}
    with np.load(f,allow_pickle=False) as saved:
        coeff_sha=hashlib.sha256(saved['coefficients'].tobytes()).hexdigest()
    # The global maximum is also the first-ranked value within its own region.
    # Materialize only that measured row and leave the other region empty.
    info={'coefficient_bytes_sha256':coeff_sha,'metric_peak':peak['metric_peak'],
          'top_prefix_physical_spans':[],'top_tail_physical_spans':[]}
    info['top_'+region+'_physical_spans']=[record]
    diagnostic=o/'actual-parent-maximum.json'
    decorated=dict(parent)
    decorated['parent_result_sha256_before_peak_annotation']=sha(r)
    decorated['independent_radial_peak_diagnostics']={'after':info,
        'all_current_physical_spans_sampled':True,'source':'actual complete G14 observer global argmax'}
    diagnostic.write_text(json.dumps(decorated,indent=2,allow_nan=False)+'\n')
    common=['--scripts',s,'--data',data]
    if not new.exists():
        run('2ecf-m12-actual-peak-h-refinement-prepare.py',*common,'--old-grid',g,
            '--old-result',diagnostic,'--old-field',f,'--prefix-elements',int(region=='prefix'),
            '--tail-elements',int(region=='tail'),'--new-knot-multiplicity',3,'--out',new)
    target=read(new)
    if target['actual_peak_radial_refinement']['selected_old_physical_elements']!=[k]:
        raise ValueError('Different span in child grid')
    oldquery=d/'exact-tail-queries.json'
    basequery=b/'entire-half-exact-tail-queries.json'
    q=o/'exact-tail-queries.json'
    prepared=w/'prepared-h488'/'exact-tail-queries.json'
    # The provisional cache was calculated from a named historical span. Accept it
    # only on equality of the actual child recipe and its full exact original parent.
    if not q.exists() and prepared.exists():
        rec=read(prepared)
        cache=Path(str(prepared)+'.npz')
        if (rec['query_file_sha256']==sha(Path(str(new)+'.queries.json'))
                and rec['old_report_sha256']==sha(oldquery)
                and rec['old_cache_sha256']==sha(Path(str(oldquery)+'.npz'))
                and rec['script_sha256']==sha(s/'2ecf-m12-extend-exact-tail-queries-local-v2.py')
                and sha(cache)==rec['endpoint_cache_sha256']):
            for source_path in prepared.parent.glob('exact-tail-queries.json*'):
                os.link(source_path,o/source_path.name)
    if not q.exists():
        run('2ecf-m12-extend-exact-tail-queries-local-v2.py','--scripts',s,
            '--manifest',s.parent/'notes/2026-11-09-db6f-tail-inc-flat17-m12-critical-r01-s64-q512-manifest.json',
            '--raw-directory',w/'raw-cache','--old-report',oldquery,'--old-cache',str(oldquery)+'.npz',
            '--old-queries',str(g)+'.queries.json','--ancestor-bundle',basequery,str(basequery)+'.npz',
            b/'entire-half-grid.json.queries.json','--queries',str(new)+'.queries.json','--out',q)
    bounds=o/'parent-bound.json'
    if not bounds.exists():
        run('6a65-m12-entire-half-continuous-correction-bounds.py',*common,'--grid',g,'--field',f,
            '--result',r,'--out',bounds)
    source=o/'original-source-bounds.json'
    if not source.exists():
        run('6a65-m12-original-common-cut-prefix-source-bounds.py',*common,'--tail-report',q,'--tail-cache',
            str(q)+'.npz','--out',source)
    solver=s/('3f95_r262_bounded_lm.py' if args.bounded_packets else '2ecf-m12-h2-inplace-cached-lm.py')
    run('2ecf-m12-refinement-execute.py',*common,'--old-grid',g,'--old-field',f,'--old-result',r,
        '--old-correction-bounds',bounds,'--new-grid',new,'--query-report',q,'--query-cache',
        str(q)+'.npz','--source-bounds',source,'--out-dir',o,
        '--solver-entry',solver,'--lambda-step','1e-13',
        '--steps',1,'--hessian-step-cap','.05','--block',24,'--normal-assembly-block',8)


if __name__=='__main__':
    main()
