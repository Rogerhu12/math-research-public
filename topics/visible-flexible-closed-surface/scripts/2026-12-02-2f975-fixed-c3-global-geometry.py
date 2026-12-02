"""Dyadic embedding and all-rigid displacement transfer for two- or five-time C3 XYZ fields."""
import argparse
from fractions import Fraction as Q
import importlib
import json
from pathlib import Path

import numpy as np

C=importlib.import_module('2026-12-02-2f975-fixed-c3-two-angular-phases')
F=importlib.import_module('2026-12-02-2f975-fixed-c3-five-time-columns')
B=importlib.import_module('2026-12-02-2f975-fixed-r436-global-geometry-transfer')
S=C.S

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('native','reference','overlay','field','seed_geometry','original_geometry','out'):p.add_argument(k,type=Path)
    a=p.parse_args()
    with np.load(a.field,allow_pickle=False) as z:five=z['c'].ndim==3
    f=(F.load if five else C.load)(a.native,a.reference,a.overlay,a.field)
    certificate=json.loads(a.seed_geometry.read_text());parent=json.loads(a.original_geometry.read_text())
    if certificate['child']!=f.base.physical or certificate['metric']!=f.metric_id or certificate['certificate']!=S.sha(a.original_geometry):
        raise ValueError('seed/metric receipt mismatch')
    old=lambda k:Q(certificate['values'][k]['exact'])
    pd=lambda k:Q(parent[k]['rational'])
    if old('material_radius_lower')<=Q(13,10):raise ValueError('old marked equator hits warp')
    c=f.c if five else np.stack(np.split(f.c,2,axis=1))
    s=f.s;n=f.phy.n;ix=f.ix
    knots=sorted([Q(0)]*5+[Q(i,s.spans) for i in range(s.spans+1)]+[Q(1)]*5+[Q(1,2)]*2)
    h=v=t=Q(0)
    for ct in c:
        for group in (ct[:,:n],np.column_stack((np.zeros(len(ct)),ct[:,n:]))):
            full=np.zeros((s.nr,n));full[ix]=group
            rows=[[Q(float(z)) for z in row] for row in np.pad(full,((3,3),(0,0)))]
            for j,row in enumerate(rows):
                if knots[j]<=Q(1,2)<=knots[j+6] and any(row):raise ValueError('moved equatorial witness')
            hh,der=B.bounds(rows,knots)
            h+=sum(hh);v+=sum(der)/pd('bare_length_lower');t+=sum(k*z for k,z in enumerate(hh))
    lip=(v/pd('mer')+t/pd('az'))/(1-Q('.000056664'))
    shift=old('total_shift')+h;total_lip=old('intrinsic_derivative')+lip
    diam=Q('3.69317385')+2*shift;mat=Q(185220032082396606602181,10**24)/diam
    image=Q('.16')-2*shift
    if not(2*total_lip<1 and 2*shift<Q('.370') and mat>Q(1,20) and image>0):raise ArithmeticError('uniform transfer failed')
    data=dict(material_radius_lower=old('material_radius_lower'),h=h,derivative=lip,total_shift=shift,
              intrinsic=total_lip,diameter=diam,material_ratio=mat,image_distance=image)
    record=dict(field=f.physical,archive=S.sha(a.field),source=S.sha(__file__),metric=f.metric_id,seed=S.sha(a.seed_geometry),
                values={k:dict(exact=str(z),decimal=float(z)) for k,z in data.items()})
    a.out.write_text(json.dumps(record));print(json.dumps(record),flush=True)
if __name__=='__main__':main()
