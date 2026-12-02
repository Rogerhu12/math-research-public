"""Rational C1, material and image bounds for a released three-sector space-time field."""
import argparse
from fractions import Fraction as Q
import importlib
import json
from pathlib import Path

import numpy as np

T=importlib.import_module('2026-12-02-2f975-fixed-three-sector-spacetime-steps')
G=importlib.import_module('2026-12-02-2f975-fixed-r436-global-geometry-transfer')
S=T.S
M=importlib.import_module('3f95_strong_waist_rich_revolution_material')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('native','reference','overlay','parent_certificate','out'):p.add_argument(n,type=Path)
    p.add_argument('--field',type=Path);p.add_argument('--k',type=float,default=.004)
    a=p.parse_args();f=S.Family(a.native,a.reference,a.overlay,a.k)
    cert=json.loads(a.parent_certificate.read_text())
    if cert['field']!=S.sha(a.overlay) or cert['source']!=S.sha(G.__file__):raise ValueError('wrong rotational-parent certificate')
    def old(n):return Q(cert[n]['rational'])
    ambient=S.ambient(f.k);ab=Q(ambient['displacement']);al=Q(ambient['derivative'])
    witness=M.Triangle(a.native);cs=f.base.s
    co=M.W.half_controls(f.base.c.reshape(cs.nr,cs.nu,3),cs.spans,3)
    radii=[]
    for j in range(6):
        z=[p+q for p,q in zip(witness.base[j],witness.sample(co,cs.ks,j),strict=True)]
        rad=witness.high if j%2==0 else witness.low
        radii.append((rad+witness.cos[j]*z[0]+witness.sin[j]*z[1]).l)
    if min(radii)<=Q(13,10):raise ArithmeticError('material witnesses touch the ambient support')
    # The ambient warp follows the existing a291 perturbation. The added
    # Fourier/quintic field uses bare, untrimmed arclength on its support.
    h=dv=du=Q(0);child=f.physical;time=None;cap_move=None
    if a.field:
        child_field=T.load(a.native,a.reference,a.overlay,a.field)
        child=child_field.physical;s=child_field.s;phy=child_field.phy;ix=child_field.ix
        knots=sorted([Q(0)]*5+[Q(i,s.spans) for i in range(s.spans+1)]+[Q(1)]*5+[Q(1,2)]*2)
        for block in np.split(child_field.c,2,axis=1):
            full=np.zeros((s.nr,phy.n));full[ix]=block
            arr=[[Q(float(v)) for v in row] for row in np.pad(full,((3,3),(0,0)))]
            for i,row in enumerate(arr):
                if knots[i]<=Q(1,2)<=knots[i+6] and any(row):raise ValueError('moving material witness')
            b,der=G.bounds(arr,knots)
            h+=sum(b);dv+=sum(der)/old('bare_length_lower');du+=sum(k*v for k,v in enumerate(b))
        time=float(np.max(abs(child_field.c[:,phy.n:])))
        u=np.linspace(0,2*np.pi/3,193)
        cap_move=[]
        for j in (1,4):
            r=np.array([1.035,1.05,1.065])
            x=(f.m.rf-r)/f.m.flat if j==1 else (r-1)/f.m.flat
            cap_move.append(max(float(np.linalg.norm((child_field.six(j,x,u,ph)-f.six(j,x,u,ph))[0],axis=-1).max())
                                 for ph in (0.,np.pi/6,np.pi/3)))
    length=(dv/old('mer')+du/old('az'))/(1-Q('.000056664'))
    sup=old('sup')+ab+h
    lip=old('intrinsic')+al*(1+old('intrinsic'))+length
    diam=Q('3.69317385')+2*sup
    mat=Q(185220032082396606602181,10**24)/diam
    image=Q('.16')-2*sup
    if not (2*lip<1 and 2*sup<Q('.37') and mat>Q(1,20) and image>0):raise ArithmeticError('global test failed')
    if 2*ab>Q('.1'):raise ArithmeticError('marked affine frame')
    vals=dict(material_radius_lower=min(radii),total_shift=sup,intrinsic_derivative=lip,diameter=diam,material_ratio=mat,image_distance=image,
              world_warp_shift=ab,world_warp_derivative=al,time_spline_shift=h,time_spline_derivative=length)
    out=dict(child=child,metric=f.metric_id,rotation_parent=cert['field'],certificate=S.sha(a.parent_certificate),
             time_max=time,old_cap_sampled_XYZ_shift=cap_move,
             values={k:dict(exact=str(v),decimal=float(v)) for k,v in vals.items()})
    a.out.write_text(json.dumps(out));print(json.dumps(out),flush=True)
if __name__=='__main__':main()
