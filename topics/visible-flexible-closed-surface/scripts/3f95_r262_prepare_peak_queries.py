#!/usr/bin/env python3
"""Prepare the exact queries for bisecting a declared G12 physical span.

Former G12 fields reached their independent sampled maximum on span 187.
This step depends only on the original grid, source, and named span. A newly
solved field can reuse the cache only if its own full query recipe matches.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

import numpy as np


def load(path):
    spec=importlib.util.spec_from_file_location(path.stem,path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--scripts',type=Path,default=Path(__file__).resolve().parent)
    p.add_argument('--work',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--span',type=int,default=187)
    p.add_argument('--recipe-only',action='store_true')
    p.add_argument('--grid',type=Path,help='Override the grid path for recipe-only calculation')
    a=p.parse_args()
    if a.grid is not None and not a.recipe_only:
        raise ValueError('Full source must use the actual reconstructed G12 grid')
    s,w,o=a.scripts.resolve(),a.work.resolve(),a.out.resolve()
    o.mkdir(parents=True,exist_ok=True)
    d=w/'h2-c2-m48-g12-04r1'
    b=w/'h487-base'
    g=a.grid.resolve() if a.grid is not None else d/'grid.json'
    grid=json.loads(g.read_text())
    oq=Path(str(g)+'.queries.json')
    if (grid['order'],grid['gauss'],len(grid['unit_mesh'])-1)!=(48,12,487) or sha(oq)!=grid['query_file_sha256']:
        raise ValueError('Incorrect parent grid')
    if not 0<=a.span<487:
        raise ValueError('Invalid physical span')
    c=load(s/'6a65-m12-entire-half-cartesian-bvp.py')
    j=load(s/'6a65-m12-global-common-cut-position-recovered.py')
    bg=load(s/'6a65-m12-original-tail-background.py')
    _,_,_,_,_,chart=c.definition(SimpleNamespace(scripts=s,data=w/'m12-prefix-data.npz.gz',
        background_tolerance=grid['background_tolerance']),j,bg)
    lo,hi=grid['unit_mesh'][a.span:a.span+2]
    mid=lo+(hi-lo)/2
    radii=set(json.loads(oq.read_text())['radii'])
    prior=len(radii)
    for G in (grid['gauss'],grid['gauss']+2):
        z,_=c.quadrature(np.array([lo,mid,hi]),G,chart)
        for point in z:
            if np.longdouble(point)*chart.total>chart.S:
                radii.add(c.exact_key(chart.radius(point)[0]))
    query={'schema':'2ecf-original-M12-physical-h-refined-union-radii-v1',
        'radii':sorted(radii,key=Q),'all_old_exact_radii_retained':True,'parent_query_file_sha256':sha(oq)}
    q=o/'grid.json.queries.json'
    payload=json.dumps(query,indent=2)+'\n'
    if q.exists() and q.read_text()!=payload:
        raise ValueError('Existing query recipe is for another physical problem')
    q.write_text(payload)
    print(json.dumps({'span':a.span,'old_radii':prior,'new_radii':len(radii),
        'added_radii':len(radii)-prior,'recipe_sha256':sha(q)}),flush=True)
    if a.recipe_only:
        return
    final=o/'exact-tail-queries.json'
    old=d/'exact-tail-queries.json'
    orig=b/'entire-half-exact-tail-queries.json'
    subprocess.run(list(map(str,[sys.executable,s/'2ecf-m12-extend-exact-tail-queries-local-v2.py',
        '--scripts',s,'--manifest',s.parent/'notes/2026-11-09-db6f-tail-inc-flat17-m12-critical-r01-s64-q512-manifest.json',
        '--raw-directory',w/'raw-cache','--old-report',old,'--old-cache',str(old)+'.npz',
        '--old-queries',oq,'--ancestor-bundle',orig,str(orig)+'.npz',b/'entire-half-grid.json.queries.json',
        '--queries',q,'--out',final])),check=True)


if __name__=='__main__':
    main()
