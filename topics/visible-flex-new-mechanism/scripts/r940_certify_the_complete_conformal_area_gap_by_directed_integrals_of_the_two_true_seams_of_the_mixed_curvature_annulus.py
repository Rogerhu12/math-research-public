"""Directed complete annulus areas from the two true edge curves and the lower material domain."""
from pathlib import Path
import json,sys
from flint import arb
import deep
from deep import rat,box,sq,dot
I=arb(1);O=arb(0);Q=rat(27,500);R=rat(93,200);B=rat(37,20);S=rat(23,25);E=rat(3,50)
class J:
    def __init__(self,v,k=0):self.v,self.k=arb(v),arb(k)
    def __add__(a,b):
        b=j(b);return J(a.v+b.v,a.k+b.k)
    __radd__=__add__
    def __neg__(a):return J(-a.v,-a.k)
    def __sub__(a,b):return a+-j(b)
    def __rsub__(a,b):return j(b)+-a
    def __mul__(a,b):
        b=j(b);return J(a.v*b.v,a.k*b.v+a.v*b.k)
    __rmul__=__mul__
    def __truediv__(a,b):
        b=j(b);q=a.v/b.v;return J(q,(a.k-q*b.k)/b.v)
    def __rtruediv__(a,b):return j(b)/a
def j(x):return x if isinstance(x,J) else J(x)
def sn(x):return J(x.v.sin(),x.v.cos()*x.k)
def cs(x):return J(x.v.cos(),-x.v.sin()*x.k)
def rt(x):
    z=x.v.nonnegative_part().sqrt();return J(z,x.k/(2*z))
def ell(v,k):
    # Integral of sqrt(1-k² sin²(2x)) using the sixteenth-order binomial expansion.
    # The integral of sin^(2n) follows by integration by parts, including the lower endpoint 0.
    si=(2*v).sin();co=(2*v).cos();vsum=v;J0=v;c=I;power=si
    for n in range(1,17):
        J0=((2*n-1)*J0-power*co/2)/(2*n);power*=si**2
        c*=rat(2*n-3,2*n)*sq(k);vsum+=c*J0
    return vsum+arb(0,abs(v)*sq(k)**17/(1-sq(k)))
def elliptic(x,k):return J(ell(x.v,k),x.k*(1-sq(k*(2*x.v).sin())).sqrt())
def ds(a,b):return sum((x*y for x,y in zip(a,b)),0)
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def ja(a):return [j(x) for x in a]
def plus(a,b,w=1):return [x+w*y for x,y in zip(a,b)]
def mul(a,w):return [x*w for x in a]
def vv(a):return [v.v for v in a]
def dd(a):return [v.k for v in a]
def norm(a):return sum(sq(x) for x in a).sqrt()
def unit(a):return mul(a,1/rt(ds(a,a)))
def upper(t,u):
    lam,m,h,cz,b=deep.parms(t);c=lam+1/lam;e=1-Q**2
    x=cs(u)*Q;y=sn(u)*Q;z=x*x*lam+y*y/lam;zp=2*x*y*(1/lam-lam)
    d=1-z*c;w=rt(d);wp=-zp*c/(2*w)
    F=[32*x*(1-Q**2/3-z*lam*rat(2,3)),32*y*(1-Q**2/3-z/lam*rat(2,3)),-z*rat(64,3)*(1+w+d)/(1+w)]
    N=[2*w*x*lam/e,2*w*y/(lam*e),2*d/e-1]
    Nu=[2*(wp*x-w*y)*lam/e,2*(wp*y+w*x)/(lam*e),-zp*2*c/e]
    D=unit(cross(Nu,N));C=plus(F,N,-R);C[2]-=cz
    b0=ds(C,D);L=-b0+rt(b0*b0+B*B-ds(C,C))
    P=plus(C,D,L);nB=mul(P,1/B)
    den=L.v*ds(cross(vv(D),dd(F)),vv(N))+L.v**2/2*ds(cross(vv(D),dd(D)),vv(N))
    return P,nB,N,den
def lower(t,u,r):
    lam,m,h,cz,b=deep.parms(t);x=r*cs(u);y=r*sn(u)
    p=sn(2*x)*E;q=-sn(2*y)*E;a=rt(1-(p*m)*(p*m));bb=rt(1-q*q/(m*m));d=rt(1-p*p*q*q)
    F=[elliptic(x,m*E)*S,elliptic(y,E/m)*S,(m*(1-cs(2*x))-(1-cs(2*y))/m)*(S*E/2)-h-cz]
    N=[p*bb*m/d,a*q/(m*d),-a*bb/d]
    C=plus(F,N,-R);return C,N,ds(C,C)-B*B
def sphereeq(t,u,r):
    lam,m,h,cz,b=deep.parms(t)
    x=r*u.cos();y=r*u.sin();p=E*(2*x).sin();q=-E*(2*y).sin()
    a=(1-sq(p*m)).sqrt();bb=(1-sq(q/m)).sqrt();d=(1-sq(p*q)).sqrt()
    v=[S*ell(x,m*E)-R*m*p*bb/d,S*ell(y,E/m)-R*a*q/(m*d),
       S*E/2*(m*(1-(2*x).cos())-(1-(2*y).cos())/m)-h-cz+R*a*bb/d]
    return sum(sq(vv) for vv in v)-B**2
def lowroot(t,u):
    bound=[]
    for upper_end in (False,True):
        a=0;b=3<<18
        while b-a>1:
            mid=(a+b)//2;s=sphereeq(t,u,rat(mid,1<<18))
            if (s>0 if upper_end else not s<0):b=mid
            else:a=mid
        bound.append(rat(b if upper_end else a,1<<18))
    r=box(*bound);U=j(u);C,N,G=lower(t,U,J(r,1))
    P,M,H=lower(t,J(u,1),J(r));rp=-H.k/G.k
    P,N,G=lower(t,J(u,1),J(r,rp));return r,P,mul(P,1/B),N
def canal(P,A,B):
    p=dd(P);v=norm(p);T=mul(p,1/v);av,bv=vv(A),vv(B)
    co=ds(av,bv);si=norm(cross(av,bv));angle=arb.atan2(si,co)
    return R*(angle*v+R*si/(1+co)*ds(plus(dd(A),dd(B)),T))
def stokes(N):
    x,y,z=N;return z.v*(x.v*y.k-y.v*x.k)/(sq(x.v)+sq(y.v))
def span(t,u):
    P,Bu,N,top=upper(t,J(u,1));r,Q,Bl,M=lowroot(t,u)
    return [top,canal(P,N,Bu),(B+R)**2*(stokes(Bu)-stokes(Bl)),canal(Q,Bl,M),S**2*r**2/2]
def enclose(t,depth):
    n=2**depth;ww=arb.pi()/(2*n);tot=[O]*5
    for i in range(n):
        u=box(i*ww,(i+1)*ww);z=span(t,u)
        if not all(v.is_finite() for v in z):return None
        tot=[a+b for a,b in zip(tot,z)]
    vals=[4*ww*v for v in tot];param=vals[-1]-4*S**2*rat(18,25)*rat(3,4)
    vals[-1]=param*box((1-E**4).sqrt(),I)
    return vals,sum(vals)
def main():
    t=arb(int(sys.argv[1]));out=Path('areas');out.mkdir(exist_ok=True)
    for d in (8,9,10,11,12,13,14,15):
        try:z=enclose(t,d)
        except (ValueError,ZeroDivisionError):z=None
        if z is None:continue
        vals,total=z;print(d,total,flush=True)
        if (t==0 and total>42) or (t==1 and total<41):
            j={'t':str(t),'n_quadrant':2**d,'five_piece_areas':list(map(str,vals)),'total':str(total),
            'initial_above_42_or_terminal_below_41':True};print(json.dumps(j,indent=2));(out/'enclosed-physical-areas.json').write_text(json.dumps(j,indent=2));return
    raise ValueError('complete enclosure did not separate areas')
if __name__=='__main__':main()
