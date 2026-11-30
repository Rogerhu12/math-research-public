"""Bound every material radius and angle of the actual frozen shoulder and its joined finite microscopic outer collar."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import numpy as np

import reach10_m3_native_dn as dn
from reach10_m3_closed_reach import geometries,bind_rim,up
from reach10_m3_closed_metric import Grid,audit
from reach10_m3_canonical_radius import CanonicalRadius
from reach10_m3_whole_support import supports

PREF='6c8195e3058c2a38aad2b038da8927dd3c6dcc5217f67402c3aa183cadb1eb5b'
COLLAR='2cab945d508ebe34a4deda532b431b904a0bba421b0f970ca840dfc08df775e8'
RAW='f1e52c0036fb960613a9bf98251231312bb8e3da7705b4f3d8b9f13a5d4b0799'


def read(path,coord):
    with np.load(path,allow_pickle=False) as f:
        return [f[k].copy() for k in (coord,'position','first','second')]


def shared_left(raw,collar,fit):
    # Use an exactly orthogonal Cayley matrix rather than its rounded storage.
    q=lambda x:Q.from_float(float(x))
    O=np.array(fit['rotation']);T=fit['translation']
    if O[2,2]!=-1 or T[:2]!=[0.,0.]:raise ValueError('Changed two-cap phase axis')
    h=q(O[1,0])/(1+q(O[0,0]));cos=(1-h*h)/(1+h*h);sin=2*h/(1+h*h)
    if cos*cos+sin*sin!=1 or abs(h)>Q(1,10**12):raise ValueError('Different planar rigid transform')
    with np.load(raw,allow_pickle=False) as f:
        data=f['coefficients'][:,0].copy()
    if len(collar[0])!=33 or collar[0][0]!=.28125 or data.shape!=(3,385,3):
        raise ValueError('Wrong true collar')
    error=[np.zeros((385,3)) for _ in range(3)]
    for j in range(3):
        for k in range(385):
            for component in ('real','imag'):
                x,y,z=[q(getattr(v,component)) for v in data[j,k]]
                v=[cos*x-sin*y,cos*y+sin*x,-z]
                if j==0 and k==0 and component=='real':v[2]+=q(T[2])
                if k==384:v=[u/2 for u in v]
                for axis in range(3):
                    a=q(getattr(collar[j+1][0,k,axis],component))
                    error[j][k,axis]=up(error[j][k,axis]+up(float(abs(v[axis]-a))))
    if max(v.max() for v in error)>1e-13:raise ValueError('Unmatched left two-jet')
    return error,dict(numerator=str(h.numerator),denominator=str(h.denominator),z_translation=T[2])


def main(a):
    pre=dn.unique(a.phase,'micro-shoulder.npz');col=dn.unique(a.phase,'joined-micro-collar.npz')
    raw=dn.unique(a.cap,'outer-collar-jets-768.npz');info=dn.read(pre.parent/'return.json')
    if any(dn.hashfile(p)!=h for p,h in ((pre,PREF),(col,COLLAR),(raw,RAW))):
        raise ValueError('Different actual phase field')
    p=read(pre,'s');c=read(col,'r')
    if any(np.any(v[-1,161:]) for v in c[1:]):
        raise ValueError('Physical shoulder and common rim have different Fourier degree')
    left,frame=shared_left(raw,c,info);end=bind_rim(p,c)
    a.out.mkdir(exist_ok=True);R={}
    if a.region=='shoulder':
        R['geometry']=geometries(p,False,128,end)
        canon=CanonicalRadius(p[0][-1])
        R['metric']=audit(p,Grid(1024),canon,end)
        R['support']=supports(pre,'s',576)
        R['canonical_arclength_shift_upper']=canon.shift
    else:
        boundary={'left':left}
        R['geometry']=geometries(c,True,128,boundary)
        R['metric']=audit(c,Grid(3072,384),None,boundary)
        # Position controls lie in the convex hull of each component's values.
        from reach10_m3_closed_reach import controls,Circle
        circle=Circle(128,384);horizontal=0.
        for i in range(len(c[0])-1):
            X=circle.bound(controls(c,i,True,boundary)[0])
            horizontal=max(horizontal,float(up(np.sqrt(np.max((X[0].sq()+X[1].sq()).h)))))
        R['horizontal_radius_upper']=horizontal
    G=R['geometry'];passed=(R['metric']['operator']<1e-6 and G['support_lower']>2/7+1e-12
        and G['radius2_upper']<(10/7)**2-1e-12
        and min(G[k] for k in ('minus_first','minus_det','plus_first','plus_det'))>0)
    R.update(passed=bool(passed),region=a.region,physical_sources=[PREF,COLLAR,RAW],exact_planar_frame=frame,
        exact_left_jet_error=[float(v.max()) for v in left],exact_right_jet_error=[float(v.max()) for v in end],
        all_t_by_axisymmetry_and_material_angular_shift=True,includes_micro_cap_interior=False)
    dn.dump(a.out/'return.json',R);print(json.dumps(R),flush=True)
    if not passed:raise RuntimeError('Continuous geometry or original relative metric gate failed in '+a.region)


if __name__=='__main__':
    z=argparse.ArgumentParser(description=__doc__)
    for k in ('phase','cap','out'):z.add_argument('--'+k,type=Path,required=True)
    z.add_argument('--region',choices=['shoulder','collar'],required=True)
    main(z.parse_args())
