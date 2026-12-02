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
    for k in ('cap','field','geometry','port','raw','seed','core-base','out'):p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--quarter',type=int,default=384);p.add_argument('--goal',type=float,default=1.18e-7);p.add_argument('--depth',type=int,default=5)
    a=p.parse_args()
    meta=read(a.cap.with_suffix('.json'));seed=read(a.seed);pd=read(a.port.with_suffix('.json'))
    assert meta['arrays']==sha(a.cap) and pd['array']==sha(a.port)==meta['new_common_finite_port']
    assert pd['raw']==sha(a.raw)==meta['new_common_raw'] and pd['field']==sha(a.field)==meta['field']
    assert pd['original_metric']==meta['fixed_metric']==seed['base_metric'] and seed['inputs']['geometry']==meta['geometry']==sha(a.geometry)
    assert sha(a.seed)=='64a7963fc865c61be43706f10785778fa9cc943f3be0e9ae2d1c10de0ea5efb1'
    fd,_,target,allr,_,_,_=field_data(a.field,a.geometry)
    assert fd['geometry'].item()==meta['fixed_metric']
    with np.load(a.cap) as cur,np.load(a.core_base) as cb,np.load(a.port) as port:
        r=cur['knots'];J=cur['jets'];odd=cur['odd'];even=cur['even']
        assert sha(a.core_base)==seed['inputs']['core_base'] and np.array_equal(r[:14],cb['knots'][:14]) and np.array_equal(J[:,:,:14],cb['jets'][:,:,:14])
        assert all(np.array_equal(cur[k],cb[k]) for k in ('odd','even','pole'))
        assert np.array_equal(port['odd'],odd) and np.array_equal(port['even'],even) and port['radius_s']==cur['rs'] and port['radius']==r[-1]
        P=port['jets'];d=[[abs(F(a)-F(b)) for a,b in zip(P[i],J[i,:,-1])] for i in range(3)]
        ks=[*map(int,odd),*map(int,odd),0,*map(int,even)]
        h=F(r[-1])-F(r[-2]);rmin=F(r[-2]);lg=[sum(v,F(0)) for v in d];dg=[sum(a*k for a,k in zip(row,ks)) for row in d]
        assert lg[0]==0
        Lift=F(15,8)/h*lg[0]+2*lg[1]+h*lg[2]/4+(dg[0]+F(2,5)*h*dg[1]+h*h*dg[2]/20)/rmin
    assert set(allr[allr>=r[0]]).issubset(r)
    table0=table(a.quarter);bank={}
    def trig(n,kind):
        if (n,kind) not in bank:
            bank[n,kind]=tuple(np.stack(t) for t in zip(*[table0(2*j,kind) for j in range(-(n//2),n//2+1)]))
        return bank[n,kind]
    finest=0;worst=None;leaves=0;best=F(max(seed['compensated_domain_upper'],seed['join_gram']))
    for i in range(13,len(r)-1):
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
                if i==len(r)-2:val+=2*(1+val)*Lift+Lift**2
                if val>F(a.goal) and d<a.depth:
                    parts=list(zip(*[halves(t) for t in rows]));mid=(xl+xr)/2
                    pending.extend([(parts[0],xl,mid,d+1),(parts[1],mid,xr,d+1)])
                else:
                    finest=max(finest,d);leaves+=1
                    if val>best:best=val;worst=(i,int(np.argmax(g)),d)
        if (i+1)%80==0:print(i+1,up(best),flush=True)
    from rotational_core import upper
    out=dict(source=sha(Path(__file__)),cap=sha(a.cap),port=sha(a.port),ideal_raw=sha(a.raw),seed=sha(a.seed),metric=meta['fixed_metric'],marked_metric=seed['marked_metric'],end_C1_correction=upper(Lift),outer_endpoint_definition='finite physical radial jets are the binary port array before multiplication by the shoulder chart factor',whole_continuous_cap_metric=up(best),quarter=a.quarter,outer_spans=len(r)-1-13,outer_leaves=leaves,depth_used=finest,worst=worst,inner_fixed_cuff_Gram=seed['compensated_domain_upper'],inner_join=seed['join_gram'],exact_two_jets_at_both_interfaces=True)
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(out)

if __name__=='__main__':main()
