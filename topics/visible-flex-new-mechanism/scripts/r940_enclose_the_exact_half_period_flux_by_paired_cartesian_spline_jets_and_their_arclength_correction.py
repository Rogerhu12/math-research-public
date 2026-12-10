"""Enclose the actual marked half-turn using paired spline differences and a common arclength primitive."""
import hashlib,json,sys
from pathlib import Path
from types import SimpleNamespace
from math import factorial
from flint import arb,ctx
import numpy as np
from scipy.interpolate import BSpline
from r940_enclose_all_horizontal_rolling_centers_and_test_the_actual_chiral_support_for_two_separated_maximizers import ar,box,diff_table

def hull(a,b):
    return a.union(b)
def band(a):
    return [np.nextafter(float(a.lower()),-np.inf),np.nextafter(float(a.upper()),np.inf)]
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
class Pair:
    """Value interval and one directional derivative."""
    def __init__(self,x,dx=0):
        self.x=x;self.d=dx
    def __add__(self,b):
        if not isinstance(b,Pair):return Pair(self.x+b,self.d)
        return Pair(self.x+b.x,self.d+b.d)
    __radd__=__add__
    def __neg__(self):return Pair(-self.x,-self.d)
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if not isinstance(b,Pair):return Pair(self.x*b,self.d*b)
        return Pair(self.x*b.x,self.d*b.x+self.x*b.d)
    __rmul__=__mul__
    def __truediv__(self,b):
        if not isinstance(b,Pair):return Pair(self.x/b,self.d/b)
        y=self.x/b.x;return Pair(y,(self.d-y*b.d)/b.x)
    def sqrt(self):
        y=self.x.sqrt();return Pair(y,self.d/(2*y))

def forms(v,a,j,c):
    vv=dot(v,v);speed=vv.sqrt();U=cross(v,a);UU=dot(U,U)
    kap=(UU/vv/vv/vv).sqrt();k=(kap*kap-c*c).sqrt()
    m=dot(U,j)/UU+(dot(U,cross(v,j))/UU-3*dot(v,a)/vv)*c/(k*speed)
    return speed,k,m

def evaljet(C,offset):
    der=[]
    for d in range(5):
        f=[arb(0)]*3
        for j in range(len(C)-1,d-1,-1):
            mult=factorial(j)//factorial(j-d)
            f=[a*offset+mult*b for a,b in zip(f,C[j])]
        der.append(f)
    return der

def field_rc(c,jets):
    X,v,a,j,s=jets;v2=dot(v,v);speed=v2.sqrt();T=[q/speed for q in v]
    U=cross(v,a);Un=dot(U,U).sqrt();B=[q/Un for q in U];n=cross(B,T)
    z=c*speed*v2/Un;aa=(1-z*z).sqrt();N=[-aa*p+z*q for p,q in zip(n,B)]
    vv=cross(T,N)
    tang=[ [Pair(x,y) for x,y in zip(v,w)] for v,w in zip(jets[1:4],jets[2:5]) ]
    _,k,m=forms(*tang,c)
    return X,T,vv,speed,k.d/speed,m.d/speed

def main():
    ctx.prec=192;cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def get(name,key):
        f=next(inp.rglob(name));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg[key];return np.load(f)
    z=get('constant-curvature-chiral-rim-with-exact-vanishing-codazzi-period.npz','curve')
    g=get('flux-closed-chiral-cap-directed-polygon-and-normal-lanes.npz','polygon')
    x=BSpline(z['knots'],z['position_controls'],9,extrapolate='periodic');d=BSpline(z['knots'],z['height_direction_controls'],9,extrapolate='periodic')
    _,kn,tab,_=diff_table(SimpleNamespace(X=x,raw=d));root=box(*map(ar,z['root_interval']));cc=ar(z['c'])
    idx=list(tab);K=len(idx);assert K==1024
    rc=[];dc=[];hi=cfg['sub'];n=K*hi;h=arb(1)/n
    for ix,i in enumerate(idx):
        mid,C=tab[i];jj=idx[(ix+K//2)%K];om,D=tab[jj]
        assert abs(om-mid)==arb(1)/2
        rc.append([[a,b,v+root*w] for a,b,v,w in C])
        dc.append([[-d-a,-e-b,(p-v)+root*(q-w)] for (a,b,v,w),(d,e,p,q) in zip(C,D)])
    def data(t0):
        ix,j=divmod(t0,hi);offset=(arb(j)-(hi-1)/2)*h
        I=box(offset-h/2,offset+h/2)
        A=evaljet(rc[ix],I);D=evaljet(dc[ix],I)
        tang=[[Pair(a.union(a+b),b) for a,b in zip(v,w)] for v,w in zip(A[1:4],D[1:4])]
        ss,kk,mm=forms(*tang,cc);XX,T,V,sp,dk,dm=field_rc(cc,A)
        return ss.d,kk.d,mm.d,XX,T,V,sp,dk,dm
    allrow=[];vmin=arb(100);diffmax=[arb(0)]*3
    for i in range(n):
        row=data(i);allrow.append(row);vmin=min(vmin,row[6].lower())
        diffmax=[max(a,abs(b).upper()) for a,b in zip(diffmax,row[:3])]
    A=-(h/2)*sum(t[0] for t in allrow[:n//2]);B=A;maxphase=arb(0);df0=arb(0);dfv=[arb(0)]*3
    for i,row in enumerate(allrow):
        dvel,dk,dm,XX,T,V,sp,_,_=row
        delta=B.union(B+h*dvel);B=B+h*dvel
        maxphase=max(maxphase,abs(delta).upper()/vmin)
        nb=int(np.ceil(float((abs(delta).upper()/(vmin*h)).upper())))+1
        assert nb<n//4,'inverse neighborhood too broad for this diagnostic'
        j=(i+n//2)%n;kdot=allrow[j][7];mdot=allrow[j][8]
        for q in range(-nb,nb+1):
            kdot=kdot.union(allrow[(j+q)%n][7]);mdot=mdot.union(allrow[(j+q)%n][8])
        kd=-dk+delta*kdot;md=-dm+delta*mdot
        w=[(kd*a-md*b)*sp for a,b in zip(V,T)]
        df0+=h*dot(XX,w);dfv=[a+h*b for a,b in zip(dfv,w)]
    assert A.overlaps(B)
    bx=[box(*map(ar,b)) for a in g['X'] for b in a]
    vals=[df0-dot(bx[j:j+3],dfv) for j in range(0,len(bx),3)]
    ij=min(range(len(vals)),key=lambda x:float(vals[x].upper()))
    ans=dict(phase='one half of the exact marked period',cells=n,correlated_speed_k_m_difference=[band(t) for t in diffmax],
        true_inverse_parameter_correction=band(maxphase),flux_at_origin=band(df0),flux_vector=[band(q) for q in dfv],
        actual_origin_node=ij,actual_origin_flux=band(vals[ij]),other_pos_origin_node=1703,other_pos_flux=band(vals[1703]))
    print(json.dumps(ans),flush=True);(out/'true-paired-half-turn-flux.json').write_text(json.dumps(ans))
if __name__=='__main__':main()
