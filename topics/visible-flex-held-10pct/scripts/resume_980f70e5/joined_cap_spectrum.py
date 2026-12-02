"""Certify physical cap Gram error by signed Laurent ranges and the physical two-by-two spectrum on every box."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import tensor_interval_geometry as I
from macro_axis_port import make
from variable_cap_edge import words
from rotational_core import deriv,size,upper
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
    for k in ('cap','field','geometry','port','raw','inner','terminal','out'):p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--quarter',type=int,default=384);p.add_argument('--goal',type=float,default=1.18e-7);p.add_argument('--depth',type=int,default=5)
    a=p.parse_args()
    meta=read(a.cap.with_suffix('.json'));inner=read(a.inner);pd=read(a.port.with_suffix('.json'));wi=read(a.terminal)
    _,actual=make({int(k):F(v) for k,v in inner['parameters'].items()},inner['order'],F(inner['lambda_ratio']));assert actual==inner and sha(a.inner)==meta['inner_port']
    assert meta['arrays']==sha(a.cap) and pd['array']==sha(a.port)==meta['new_common_finite_port']
    assert pd['raw']==sha(a.raw)==meta['new_common_raw'] and pd['field']==sha(a.field)==meta['field']
    assert pd['original_metric']==meta['fixed_metric']==inner['physical_metric'] and meta['geometry']==sha(a.geometry)
    assert wi['port']==sha(a.port) and wi['raw']==sha(a.raw)
    assert sha(a.terminal)=='a36fe1ec095dc73756c913a818b1b62dbb723eabc954fe2bc6726f0bb6b65050'
    fd,_,target,allr,_,_,_=field_data(a.field,a.geometry)
    assert fd['geometry'].item()==meta['fixed_metric']
    with np.load(a.cap) as cur,np.load(a.port) as port:
        r=cur['knots'];J=cur['jets'];odd=cur['odd'];even=cur['even']
        assert F(r[0])==F(inner['radius']);rows=words(inner['port'],odd,even);rows[0][2*len(odd)]+=F(meta['inner_height_shift'])
        h=F(r[1])-F(r[0]);ks=[*map(int,odd),*map(int,odd),0,*map(int,even)]
        d=[[abs(v-F(w)) for v,w in zip(row,J[i,:,0])] for i,row in enumerate(rows)]
        lg=[sum(row,F(0)) for row in d];dg=[sum(j*v for j,v in zip(ks,row)) for row in d]
        First=F(15,8)*lg[0]/h+2*lg[1]+h*lg[2]+(dg[0]+h*dg[1]+h*h*dg[2])/F(r[0])
        assert np.array_equal(port['odd'],odd) and np.array_equal(port['even'],even) and port['radius_s']==cur['rs'] and port['radius']==r[-1]
        P=port['jets'];d=[[abs(F(a)-F(b)) for a,b in zip(P[i],J[i,:,-1])] for i in range(3)]
        ks=[*map(int,odd),*map(int,odd),0,*map(int,even)]
        h=F(r[-1])-F(r[-2]);rmin=F(r[-2]);lg=[sum(v,F(0)) for v in d];dg=[sum(a*k for a,k in zip(row,ks)) for row in d]
        assert lg[0]==0
        Lift=F(15,8)/h*lg[0]+2*lg[1]+h*lg[2]/4+(dg[0]+F(2,5)*h*dg[1]+h*h*dg[2]/20)/rmin
    # The R224 smooth analytic correction is applied on its original fixed physical interval even if that interval is subdivided.
    rim_l=F(1324869636208885,4503599627370496);rim_R=F(r[-1]);rw=rim_R-rim_l
    D=[list(map(F,v)) for v in wi['terminal_difference_L1_by_radial_and_angular_order']]
    H=[list(map(F,x)) for x in [(0,0,0,10,-15,6),(0,0,0,-4,7,-3),(0,0,0,F(1,2),-1,F(1,2))]]
    Final=sum(D[j][0]*size(deriv(v))*rw**(j-1)+D[j][1]*size(v)*rw**j/rim_l for j,v in enumerate(H))
    assert set(allr[allr>=r[0]]).issubset(r)
    table0=table(a.quarter);bank={}
    def trig(n,kind):
        if (n,kind) not in bank:
            bank[n,kind]=tuple(np.stack(t) for t in zip(*[table0(2*j,kind) for j in range(-(n//2),n//2+1)]))
        return bank[n,kind]
    finest=0;worst=None;leaves=0;best=F(inner['marked_cuff_to_edge'])
    for i in range(len(r)-1):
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
                delta=F(0)
                if i==0:delta+=First
                if i==len(r)-2:delta+=Lift
                if xr>=rim_l:delta+=Final
                val+=2*(1+val)*delta+delta**2
                if val>F(a.goal) and d<a.depth:
                    parts=list(zip(*[halves(t) for t in rows]));mid=(xl+xr)/2
                    pending.extend([(parts[0],xl,mid,d+1),(parts[1],mid,xr,d+1)])
                else:
                    finest=max(finest,d);leaves+=1
                    if val>best:best=val;worst=(i,int(np.argmax(g)),d)
        if (i+1)%80==0:print(i+1,up(best),flush=True)
    out=dict(source=sha(Path(__file__)),cap=sha(a.cap),port=sha(a.port),ideal_raw=sha(a.raw),terminal=sha(a.terminal),inner=sha(a.inner),metric=meta['fixed_metric'],marked_metric=inner['fixed_metric'],inner_C1=upper(First),finite_outer_C1=upper(Lift),ideal_outer_C1=upper(Final),whole_continuous_cap_metric=up(best),quarter=a.quarter,outer_spans=len(r)-1,outer_leaves=leaves,depth_used=finest,worst=worst,inner_analytic_Gram=inner['marked_cuff_to_edge'],exact_two_jets_at_both_interfaces=True)
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(out)

if __name__=='__main__':main()
