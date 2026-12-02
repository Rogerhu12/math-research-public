"""At a prescribed material point, enclose both physical principal strains of the exact polar Hermite representative."""
import argparse,json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import mpmath as mp
from affine_macro_cartan import field_data,fl
from affine_macro_polynomials import atoms,background
from rotational_core import polynomial,deriv
from cartesian_band_domain import sha,read

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cap','field','geometry','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--radius',required=True);p.add_argument('--angle-pi',required=True)
    a=p.parse_args()
    meta=read(a.cap.with_suffix('.json'));fd,_,ctrl,_,_,_,_=field_data(a.field,a.geometry)
    assert meta['arrays']==sha(a.cap) and meta['field']==sha(a.field) and meta['geometry']==sha(a.geometry) and meta['fixed_metric']==fd['geometry'].item()
    r=F(a.radius);q=F(a.angle_pi)
    with np.load(a.cap) as z:
        rr=list(map(F,z['knots']));J=z['jets'];mm=list(map(int,z['odd']));ee=[0,*map(int,z['even'])]
    j=np.searchsorted(rr,r,side='right')-1
    assert 13<=j<len(rr)-2
    l,u=rr[j:j+2];h=u-l
    [atom]=[(x,y) for x,y in atoms(l,u) if x<=r<y]
    w,_=background(*atom,fl.K,rr[-1],ctrl);d=(r-atom[0])/(atom[1]-atom[0])
    w=sum(F(int(v),w.den)*d**k for k,v in enumerate(w.a[:,0]))
    M=mp.iv;M.dps=65
    def iv(v):return M.mpf(v.numerator)/v.denominator
    th=iv(q)*M.pi
    v=[M.mpf(0) for _ in range(3)];t=v.copy()
    shift=0
    for c,ks in enumerate((mm,mm,ee)):
        for k in ks:
            pp=polynomial(list(map(F,J[:,shift,j])),list(map(F,J[:,shift,j+1])),h)
            f=(r-l)/h
            val=sum(s*f**b for b,s in enumerate(pp));dr=sum(s*f**b for b,s in enumerate(deriv(pp)))/h
            cs=M.cos(k*th);sn=M.sin(k*th)
            v[c]+=iv(dr)*(sn if c==1 else cs)
            t[c]+=iv(val)*k*(cs if c==1 else -sn)
            shift+=1
    dot=lambda x,y:sum(q*r for q,r in zip(x,y))
    E=iv(1+w*w);rr=iv(r)
    A=dot(v,v)/E-1;B=dot(v,t)/(M.sqrt(E)*rr);C=dot(t,t)/rr**2-1
    mid=(A+C)/2;rad=M.sqrt(((A-C)/2)**2+B**2)
    spec=[abs(mid-rad),abs(mid+rad)]
    outward=lambda x:[math.nextafter(float(x.a),-math.inf),math.nextafter(float(x.b),math.inf)]
    box=[outward(t) for t in spec];norm=list(map(max,zip(*box)))
    rec=dict(source=sha(Path(__file__)),cap=sha(a.cap),field=sha(a.field),geometry=sha(a.geometry),fixed_metric=meta['fixed_metric'],material_radius=str(r),angle_over_pi=str(q),radial_span=int(j),physical_Gram=[outward(g) for g in (A,B,C)],spectral_norm=norm)
    a.out.write_text(json.dumps(rec,indent=2)+'\n');print(norm)
if __name__=='__main__':main()
