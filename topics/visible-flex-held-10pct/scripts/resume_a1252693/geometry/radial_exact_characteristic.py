"""Certify a continuous angular incompatibility on one exact slice of the accepted M48 radial level-two Hermite field."""
import argparse,hashlib,json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np

FIELD='6a8fc71e79a9c309ada1e0cc0658bbff98704b1762c96fcaa7e108a3e81a8e08'
GEOMETRY='479440e5e1e9c97875e6c11d7e55975f871c76b65142f62462d44c38107cbc0d'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def dy(x):return F(float(x))
def bound(x):
    q=10**12
    return dict(lower_numerator=str(math.floor(q*x)),upper_numerator=str(math.ceil(q*x)),denominator=str(q),display=float(x))
def interval(lo,hi):return dict(lower=bound(lo),upper=bound(hi))
def bez(c,z):
    while len(c)>1:c=[(1-z)*l+z*h for l,h in zip(c[:-1],c[1:],strict=True)]
    return c[0]
def trig(z,sin):
    assert 0<=z<1
    term=z if sin else F(1);sm=term
    for j in range(1,19):
        k=2*j+int(sin);term=-term*z*z/(k*(k-1));sm+=term
    k=38+int(sin);nxt=-term*z*z/(k*(k-1))
    return sm+nxt,sm
def linear(c,ranges):
    low=high=F(0)
    for a,(l,h) in zip(c,ranges,strict=True):
        low+=a*(l if a>=0 else h);high+=a*(h if a>=0 else l)
    return low,high
def maxabs(pair):return max(abs(pair[0]),abs(pair[1]))
def product(a,b):
    q=[x*y for x in a for y in b];return min(q),max(q)

def run(a):
    root=a.ring;ret=json.loads((root/'final.json').read_bytes());g=root/ret['geometry'];f=root/ret['field']
    assert sha(f)==ret['field_sha256']==FIELD and sha(g)==ret['geometry_file_sha256']==GEOMETRY
    assert ret['accepted'] and ret['theta_modes']==48 and ret['levels_radial']=='level2' and ret['unforced_original_physical_rows']==1748328
    with np.load(f) as z:
        i=6534;t=z['x'];assert len(t)==9012
        l,r=map(dy,t[i:i+2]);left=[dy(v) for v in z['y'][:,i]];right=[dy(v) for v in z['y'][:,i+1]]
        vl=[dy(v) for v in z['dy'][:,i]];vr=[dy(v) for v in z['dy'][:,i+1]]
        assert z['geometry'].item()==ret['metric'] and len(left)==97
    ufrac=F(5,8);x=l+(r-l)*ufrac;dt=r-l
    Y=[bez([y0,y0+dt*d0/3,y1-dt*d1/3,y1],ufrac) for y0,d0,y1,d1 in zip(left,vl,right,vr,strict=True)]
    u,p=Y[:48],Y[48:];n=[2*j for j in range(1,49)]
    geo=json.loads(g.read_bytes());cells=geo['log_bernstein'];pieces=[c for c in cells if F(c[0])<x<F(c[1])]
    assert len(pieces)==1;ll,rr,raw=pieces[0];ac=list(map(F,raw));start,end=F(ll),F(rr)
    sc=(x-start)/(end-start);aspect=bez(ac,sc);der=bez([5*(b-a)/(end-start) for a,b in zip(ac[:-1],ac[1:],strict=True)],sc)
    assert aspect>0;A=1+der/aspect
    assert F(cells[-1][1])>x and aspect*F(11,10**6)<F(1,40000)
    assert min(F(v[1]) for v in geo['macro_affine']['windows'])>F(11,10**6)
    # R194 encloses both the returned and analytic chart radii on the micro interval.
    wb=F(1,40000);E=(F(1),1+wb**2)
    thlo=F(574,100000);thhi=F(575,100000)
    def data(l,h):
        cs=[(trig(q*h,False)[0],trig(q*l,False)[1]) for q in n]
        sn=[(trig(q*l,True)[0],trig(q*h,True)[1]) for q in n]
        pr=linear(p[1:],cs);one=(1+p[0]+pr[0],1+p[0]+pr[1])
        utt=linear([-q*q*z for q,z in zip(n,u,strict=True)],cs);t2=product(E,utt)
        ut=linear([-q*z for q,z in zip(n,u,strict=True)],sn)
        B=linear([q*(v-w) for q,v,w in zip(n,u,p[1:],strict=True)],sn)
        S=(one[0]+t2[0],one[1]+t2[1])
        D=(1-wb**2*(maxabs(ut)**2+maxabs(one)**2),F(1))
        return S,D,B
    s0=data(thlo,thlo)[0];s1=data(thhi,thhi)[0];_,D,B=data(thlo,thhi)
    assert s0[1]<0<s1[0] and A<0 and D[0]>F(999,1000)
    nlo=(-A)*D[0]-E[1]*maxabs(B)**2;assert nlo>F(14,100)
    out=dict(source=sha(Path(__file__)),field=FIELD,geometry=GEOMETRY,original_unit=sha(root/'final.json'),metric=ret['metric'],
             radial_cell=i,original_left=str(l),original_right=str(r),interpolation_fraction=str(ufrac),exact_log_radius=str(x),
             original_quintic=[ll,rr],theta_bracket=[str(thlo),str(thhi)],physical_A=bound(A),
             S_at_left=interval(*s0),S_at_right=interval(*s1),physical_D_over_bracket=interval(*D),
             physical_B_over_bracket=interval(*B),positive_lower_bound_for_N_at_every_zero=bound(nlo),
             implication='Continuous S vanishes inside this rational angle bracket; for every such zero, the original undivided source N exceeds 14/100.')
    a.out.write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--ring',type=Path,required=True);p.add_argument('--out',type=Path,required=True);run(p.parse_args())
