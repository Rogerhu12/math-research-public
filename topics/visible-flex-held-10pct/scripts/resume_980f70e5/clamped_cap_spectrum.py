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
    for k in ('cap','shoulder','field','geometry','proof','arc','core','core-base','out'):p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--quarter',type=int,default=384);p.add_argument('--goal',type=float,default=1.18e-7);p.add_argument('--depth',type=int,default=5)
    a=p.parse_args()
    old=read(a.proof)
    meta=read(a.cap.with_suffix('.json'))
    assert meta['arrays']==sha(a.cap) and old['shoulder']==sha(a.shoulder)==meta['shoulder']
    assert old['cap']==sha(a.arc)=='2c46e522806619fe278b7ab6961e95538f6b80e6f76552a15bf42cc3493941ef'
    assert sha(a.proof)=='fe1adfd3d47aac2466525c80c25d2c0ff55fa203dc2222c948f9d826413fbc05'
    assert sha(a.core)=='7d1dd456a63bd918ed1763e7aed423d03490d95ca7607dedb6c6b3330d88e9cb'
    core=read(a.core)
    assert core['inputs']['cap']==sha(a.core_base)=='3fc5c41a5bb9053d5ccf4bb1ca44fcfd9b2568bbbc97904824042d966a7d614c'
    assert core['fixed_metric']==meta['fixed_metric'] and core['inputs']['field']==meta['field'] and core['inputs']['geometry']==meta['geometry']
    assert core['new_unmarked_core_metric_error']==0 and core['blend_outer_index']==13
    assert old['exact_two_jets_at_both_interfaces'] and old['metric']==meta['fixed_metric']
    assert meta['field']==sha(a.field) and meta['geometry']==sha(a.geometry)
    fd,_,target,allr,_,_,_=field_data(a.field,a.geometry)
    assert fd['geometry'].item()==meta['fixed_metric']
    with np.load(a.cap) as z:
        r=z['knots'];J=z['jets'];odd=z['odd'];even=z['even']
    with np.load(a.arc) as arc, np.load(a.core_base) as core_base, np.load(a.cap) as cur, np.load(a.shoulder) as sh:
        assert np.array_equal(r[:14],core_base['knots'][:14]) and np.array_equal(J[:,:,:14],core_base['jets'][:,:,:14])
        assert np.array_equal(r[-2:],arc['knots'][-2:]) and np.array_equal(J[:,:,-1],arc['jets'][:,:,-1])
        assert all(np.array_equal(cur[k],arc[k]) for k in ('odd','even','rs','terminal_shoulder'))
        assert np.array_equal(sh['jets'][:,:,-1],cur['terminal_shoulder'])
        assert all(np.array_equal(cur[k],core_base[k]) for k in ('odd','even','pole'))
    assert set(allr[allr>=r[0]]).issubset(r) and r[-1]==allr[-1]
    lift=list(map(F,core['scalar_lift_coefficients']));L=F(r[13])-F(r[0])
    table0=table(a.quarter);bank={}
    def trig(n,kind):
        if (n,kind) not in bank:
            bank[n,kind]=tuple(np.stack(t) for t in zip(*[table0(2*j,kind) for j in range(-(n//2),n//2+1)]))
        return bank[n,kind]
    finest=0;worst=None;leaves=0;Lift=F(old['end_C1_correction']);best=F(0)
    for i in range(len(r)-1):
        x0,x1=F(r[i]),F(r[i+1]);width=x1-x0
        src=powers(r[i:i+2],J[:,:,i:i+2])
        if i<13:
            restricted=aff(lift,(x0-F(r[0]))/L,width/L)
            lo,hi=iv_column(restricted);jz=2*len(odd)
            src[0][:,jz],src[1][:,jz]=iadd((src[0][:,jz],src[1][:,jz]),(lo[:,0],hi[:,0]))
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
    out=dict(source=sha(Path(__file__)),base_certificate=sha(a.proof),shoulder=sha(a.shoulder),cap=sha(a.cap),metric=old['metric'],
             signed_rotational_core=sha(a.core),arc=sha(a.arc),unmarked_inner_metric_error=0,exact_two_jets_at_both_interfaces=True,whole_continuous_cap_metric=up(best),quarter=a.quarter,positive_spans=len(r)-1,leaves=leaves,depth_used=finest,worst=worst)
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(out)

if __name__=='__main__':main()
