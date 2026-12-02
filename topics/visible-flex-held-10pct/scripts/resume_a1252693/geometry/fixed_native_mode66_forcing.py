"""Resolve the exact sum harmonics producing the first missing Darboux row at the paid lifted ring's defect maximum."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import numpy as np
from affine_macro_model import metric_key,specification,install_background
from annulus_lobatto import Annulus,Q,fl,physical,restrict_or_lift


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def saved(v):return dict(value=float(v),numerator=str(v.numerator),denominator=str(v.denominator))


def run(a):
    receipt=read(a.partial_replay);g=read(a.geometry);assert sha(a.field)==receipt['field']
    with np.load(a.field) as z:
        t=z['x'];u=z['y'].T;v=z['dy'].T;c=z['coefficients'];H=z['Hphysical'];metric=z['geometry'].item()
    assert metric_key(g)==metric==receipt['metric'] and g==specification(g['log_bernstein'],c) and H.shape==(32,)
    loc=receipt['levels']['40']['original_starting_peak'];assert loc==receipt['levels']['48']['original_starting_peak']
    assert loc['kind']=='node' and loc['frequency']==66 and loc['equation']=='projected_Darboux'
    fl.RO=Q(1,100000);B=g['log_bernstein'];mesh=fl.numerical([(Q(lo),Q(hi),list(map(Q,x))) for lo,hi,x in B])
    m=40;md=Annulus(mesh,np.r_[H,np.zeros(8)],np.zeros(40),512);install_background(md,c)
    node=loc['node'];sl=slice(node,node+1);ym=restrict_or_lift(u[sl],m);vm=restrict_or_lift(v[sl],m)
    rr,warr,Aarr=md.background(t[sl]);assert float(rr[0])==loc['radius']
    f,guard=physical(md,t[sl],ym,vm)
    sampled=float(f[0,m+33]);assert abs(sampled-loc['value'])<2e-13
    w=F(float(warr[0]));w2=F(float(warr[0]*warr[0]));E=F(float(1+warr[0]*warr[0]));A=F(float(Aarr[0]))
    data=[];totals=[F(0) for _ in range(6)]
    names=('p_times_radial_p','E_utt_times_radial_p','A_p_square','A_p_utt','A_w2_ut_square','minus_E_p_theta_minus_ut_square')
    for j in range(1,17):
        k=33-j;factors=[F(0) for _ in names]
        for i,h in ((j,k),(k,j)):
            ui,uh=F(u[node,i-1]),F(u[node,h-1]);pi,ph=F(u[node,32+i]),F(u[node,32+h]);vh=F(v[node,32+h])
            ni,nh=2*i,2*h
            row=(pi*vh,-E*ni**2*ui*vh,A*pi*ph,-A*pi*nh**2*uh,-A*w2*ni*nh*ui*uh,E*ni*nh*(pi-ui)*(ph-uh))
            factors=[z+y/2 for z,y in zip(factors,row,strict=True)]
        totals=[z+y for z,y in zip(totals,factors,strict=True)]
        data.append(dict(frequencies=[2*j,2*k],total=saved(sum(factors)),by_term={n:float(vv) for n,vv in zip(names,factors,strict=True)}))
    real=sum(totals);abs_sum=sum(abs(F(x['total']['numerator'])/F(x['total']['denominator'])) for x in data)
    diff=abs(F(sampled)-real);assert diff<F(1,10**12)
    report=dict(source=sha(Path(__file__)),field=sha(a.field),geometry=sha(a.geometry),partial_replay=sha(a.partial_replay),
                node=int(node),radius=float(rr[0]),frequency=66,E=float(E),A=float(A),w=float(w),physical_row=sampled,
                exact_real_trigonometric_coefficient=saved(real),difference_from_original_sampled=saved(diff),sum_abs_pairs=saved(abs_sum),
                by_term={n:saved(vv) for n,vv in zip(names,totals,strict=True)},pair_contributions=sorted(data,key=lambda x:-abs(x['total']['value'])),
                scope='Finite zero-lift forcing of the original strong M32 ring. Real trigonometric polynomial on this node; no retained M32 linear frequency can generate 66 or have a difference frequency 66.')
    a.out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('field','geometry','partial-replay','out'):p.add_argument('--'+n,type=Path,required=True)
    run(p.parse_args())
