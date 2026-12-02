"""Certify physical cap Gram error by signed Laurent ranges and the physical two-by-two spectrum on every box."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import tensor_interval_geometry as I
from angular_chart import inverse_chart_square
from rotational_core import aff
from interval_tail_metric import add as iadd
from coupled_prefix_metric import powers
from affine_macro_cartan import field_data
from affine_macro_polynomials import atoms,background
from annulus_lobatto import fl
from cartesian_band_domain import read,sha,up
from cartesian_rim_registration import table
from coupled_cap_metric import field
from geometry_f9f458c8_q20_metric_algebra import numerators,iv_column,restrict_power
from interval_prefix_metric import psub,pmul
from refined_spectral_bound import controls,halves,hull,norm


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cap','field','geometry','inner','out'):p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--quarter',type=int,default=384);p.add_argument('--goal',type=float,default=1.18e-7);p.add_argument('--depth',type=int,default=5)

    a=p.parse_args()
    meta=read(a.cap.with_suffix('.json'));inner=read(a.inner.with_suffix('.json'))
    assert meta['arrays']==sha(a.cap) and inner['arrays']==sha(a.inner) and meta['raw']==inner['raw']=='9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7'
    assert sha(a.field)=='7e6ea4c0747c634abebc0227fb8318ac6d27e016e76a1d1737020963687c4c0c' and sha(a.geometry)=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30'
    fd,_,target,allr,_,_,_=field_data(a.field,a.geometry)
    assert fd['geometry'].item()=='c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159'
    with np.load(a.cap) as z,np.load(a.inner) as e:
        r=z['knots'];J=z['jets'];odd=z['odd'];even=z['even']
        assert r[0]==e['radius'] and r[-1]==fd['R'].item() and np.array_equal(J[:,:,0],e['jets']) and np.array_equal(odd,e['odd']) and np.array_equal(even,e['even'])
    start=0
    table0=table(a.quarter);bank={}
    def trig(n,kind):
        if (n,kind) not in bank:
            bank[n,kind]=tuple(np.stack(t) for t in zip(*[table0(2*j,kind) for j in range(-(n//2),n//2+1)]))
        return bank[n,kind]
    finest=0;worst=None;leaves=0;best=F(0)
    for i in range(start,len(r)-1):
        x0,x1=F(r[i]),F(r[i+1]);width=x1-x0
        src=powers(r[i:i+2],J[:,:,i:i+2])
        for x,y in atoms(x0,x1):
            raw=restrict_power(src,(x-x0)/width,(y-x)/width)
            A,B,C,_=numerators(raw,iv_column([F(0)]),iv_column([x,y-x]),y-x,odd,even)
            W,_=background(x,y,fl.K,F(r[-1]),target)
            w=iv_column([F(v,W.den) for v in W.a[:,0]])
            A=psub(A,pmul(w,w))
            pending=[([controls(t) for t in (A,B,C,w)],x,y,0)]
            while pending:
                rows,xl,xr,d=pending.pop()
                aa,bb,cc,ww=[hull(t) for t in rows]
                A0,B0,C0=[field(tuple(v[:,None] for v in t),trig(len(t[0]),kind)) for t,kind in ((aa,0),(bb,1),(cc,0))]
                A0=A0[0][0],A0[1][0];B0=B0[0][0],B0[1][0];C0=C0[0][0],C0[1][0]
                er=I.add(I.exact(1.),I.square(ww))
                radius=(I.dn(float(xl)),I.up(float(xr)))
                g=norm(I.div(A0,er),I.div(B0,I.mul(radius,I.sqrt(er))),I.div(C0,I.square(radius)))
                val=F(float(np.max(g)))
                if val>F(a.goal) and d<a.depth:
                    parts=list(zip(*[halves(t) for t in rows]));mid=(xl+xr)/2
                    pending.extend([(parts[0],xl,mid,d+1),(parts[1],mid,xr,d+1)])
                else:
                    finest=max(finest,d);leaves+=1
                    if val>best:best=val;worst=(i,int(np.argmax(g)),d)
        if (i+1)%80==0:print(i+1,up(best),flush=True)
    out=dict(source=sha(Path(__file__)),field=sha(a.field),geometry=sha(a.geometry),cap=sha(a.cap),finite_inner=sha(a.inner),raw=meta['raw'],
             domain=[float(r[0]),float(r[-1])],complete_angular_band_Gram=up(best),quarter=a.quarter,spans=len(r)-1,leaves=leaves,depth_used=finest,worst=worst,
             scope='Actual finite Cartesian Hermite collar with its own two endpoints. Analytic endpoint lifts require separate proof.')
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(out)

if __name__=='__main__':main()
