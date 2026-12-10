"""Directed material-to-support inversion for the actual 0.15 macro waist. All interval arithmetic is outward binary64."""
import sys,hashlib,json
from pathlib import Path
import numpy as np
D=np.float64
def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
class I:
    __array_priority__=1000
    def __init__(self,l,h=None):self.l=np.asarray(l,dtype=D);self.h=self.l if h is None else np.asarray(h,dtype=D)
    def __add__(x,y):
        y=box(y);return I(down(x.l+y.l),up(x.h+y.h))
    __radd__=__add__
    def __neg__(x):return I(-x.h,-x.l)
    def __sub__(x,y):return x+(-box(y))
    def __rsub__(x,y):return box(y)+(-x)
    def __mul__(x,y):
        y=box(y);a=x.l*y.l;b=x.l*y.h;c=x.h*y.l;d=x.h*y.h
        return I(down(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=box(y)
        if np.any(y.l<=0):raise ValueError('nonpositive interval denominator')
        return x*I(down(1/y.h),up(1/y.l))
    def square(x):return I(np.where((x.l<=0)&(x.h>=0),0.,down(np.minimum(x.l*x.l,x.h*x.h))),up(np.maximum(x.l*x.l,x.h*x.h)))
    def root(x):
        if np.any(x.l<=0):raise ValueError(('nonpositive square root',float(np.min(x.l))))
        return I(down(np.sqrt(x.l)),up(np.sqrt(x.h)))
    def mag(x):return up(np.maximum(abs(x.l),abs(x.h)))
    def at(x,i):return I(x.l[i],x.h[i])
def box(x):return x if isinstance(x,I) else I(x)
def q(a,b=1):return I(a)/I(b)
def ext(x,y):return I(np.minimum(x.l,y.l),np.maximum(x.h,y.h))
def sym(x):return I(-x,x)
pi=I(3.1415926535897927,3.1415926535897936)
def circle_lookup(n):
    z=I(np.arange(2*n+1,dtype=D))*(pi/(4*n));z2=z.square()
    st=z;ct=I(np.ones(2*n+1));ss=st;cc=ct
    for i in range(1,14):
        st=-st*z2/((2*i)*(2*i+1));ct=-ct*z2/((2*i-1)*(2*i));ss=ss+st;cc=cc+ct
    ss=ss+sym((st*z2/(28*29)).mag());cc=cc+sym((ct*z2/(27*28)).mag())
    # Each quadrant has exactly 2*n half-step intervals.
    return ss,cc
def trig(i,n,tab):
    i=np.mod(i,8*n);quadr=i//(2*n);j=i%(2*n)
    s,c=(x.at(j) for x in tab)
    def choose(a,b,c,d):
        return I(np.choose(quadr,[a.l,b.l,c.l,d.l]),np.choose(quadr,[a.h,b.h,c.h,d.h]))
    return choose(c,-s,-c,s),choose(s,c,-s,-c)
def curve(bounds,n,tab,i,cell=False):
    mode,coef=bounds;vals=[(I(0),I(0)) for _ in range(5)]
    # Include the circle summand as a separate exact term.
    for k,w in zip(mode,coef):
        k=int(k);cr,ci=trig(i*k,n,tab)
        for d in range(5):
            a,b=vals[d];xr=cr*float(w.real)-ci*float(w.imag);xi=ci*float(w.real)+cr*float(w.imag)
            vals[d]=a+xr,b+xi;cr,ci=-k*ci,k*cr
    if cell:
        h=pi/(4*n)
        for d,(a,b) in enumerate(vals):
            # Integer powers may exceed the exact-integer binary64 range.
            error=I(0)
            for k,w in zip(mode,coef):
                fac=I(1)
                for _ in range(d+1):fac=fac*abs(int(k))
                error=error+fac*(I(abs(float(w.real)))+abs(float(w.imag)))
            e=(error*h).mag();vals[d]=a+sym(e),b+sym(e)
    return vals
def dot(v,w):return v[0]*w[0]+v[1]*w[1]
def det(v,w):return v[0]*w[1]-v[1]*w[0]
def initial(values):
    x,v,a,j,k=values;l2=v[0].square()+v[1].square();speed=l2.root()
    p=dot(v,a)/l2;pd=(dot(a,a)+dot(v,j))/l2-2*p.square()
    beta=det(v,a)/l2;g=det(v,j)/l2;bd=g-2*p*beta
    bdd=(det(a,j)+det(v,k))/l2-2*p*g-2*pd*beta-2*p*bd
    return speed,speed*(pd+p.square()),beta,bd,bdd,(v[1]/speed,-v[0]/speed)
def ell(c,s,delta,amplitude):
    d2=delta.square();d=c.square()+d2*s.square();v=d.root()
    dp=2*(d2-1)*s*c;dd=2*(d2-1)*(c.square()-s.square())
    u=amplitude*d2/(d*v);ld=dp/d
    u1=-q(3,2)*u*ld;u2=u*(q(15,4)*ld.square()-q(3,2)*dd/d)
    return v,u,u1,u2
def cumulative(edges,second,h):
    left=edges.at(slice(None,-1));right=edges.at(slice(1,None))
    a=h*(left+right)/2+sym((h*h*h*second/12).mag())
    # Pairwise partial sums are bounded by n*u/(1-n*u) times total absolute mass.
    sl=np.r_[0.,np.cumsum(a.l)];sh=np.r_[0.,np.cumsum(a.h)]
    e=(I(len(a.l))*I(2.3e-16)*I(len(a.l))*float(np.max(a.mag()))).mag()
    lo=down(sl-e);hi=up(sh+e);lo[0]=hi[0]=0.
    return I(lo,hi)
def run(root,out,n=65536):
    out.mkdir(exist_ok=True);path,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz')
    if hashlib.sha256(path.read_bytes()).hexdigest()!='6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae':raise ValueError('different initial closed sphere')
    with np.load(path) as z:mode=np.r_[1,z['horizontal_modes']];coef=np.r_[1.+0j,z['H'][0,0]]
    if np.any(coef.imag!=0) or np.any(mode%2!=1):raise ValueError('waist reflection assumptions')
    tab=circle_lookup(n);grid=np.arange(n+1,dtype=np.int64);mid=2*grid[:-1]+1;edge=2*grid
    h=pi/(2*n);t=q(3,20);R=q(225,1000);bb=q(110,1000);d=q(2,100)
    block=(mode,coef);bound=initial(curve(block,n,tab,mid,True));nodes=initial(curve(block,n,tab,edge))
    S0=cumulative(nodes[0],bound[1],h);P=4*S0.at(-1)
    ce,se=trig(edge,n,tab);cm,sm=trig(mid,n,tab);eps=(h/2).mag();cm=cm+sym(eps);sm=sm+sym(eps)
    ve=ell(ce,se,d,0)[0];vm=ell(cm,sm,d,0)[0];d2=d.square();dp=2*(d2-1)*sm*cm;dd=2*(d2-1)*(cm.square()-sm.square())
    vpp=dd/(2*vm)-dp.square()/(4*vm*vm*vm);Ie=4*cumulative(ve,vpp,h).at(-1)
    aa=(P-2*pi*R)/Ie-bb
    def target(arg):
        speed,spp,b,bd,bdd,(c,s)=arg;_,u,u1,u2=ell(c,s,d,aa);_,v,v1,v2=ell(s,c,d,bb)
        # The second ellipse swaps cos and sin, hence reverses its first angular derivative.
        rho=R+u+v;rhop=u1-v1;rhopp=u2+v2
        return (1-t)*speed+t*rho*b,(1-t)*spp+t*(rhopp*b*b*b+3*rhop*b*bd+rho*bdd)
    vt,_=target(nodes);vt_cell,vt2=target(bound)
    if float(vt_cell.l.min())<=0:raise ArithmeticError('moving support has no positive speed')
    St=cumulative(vt,vt2,h)
    if np.any(np.diff(St.l)<=0) or np.any(np.diff(St.h)<=0) or not (St.l[-1]<=S0.h[-1] and St.h[-1]>=S0.l[-1]):raise ArithmeticError(("quarter return",St.l[-1],St.h[-1],S0.l[-1],S0.h[-1]))
    A=np.maximum(0,np.searchsorted(St.h,S0.l,'right')-1);B=np.minimum(n,np.searchsorted(St.l,S0.h,'left'))
    A=np.minimum(A,n-1);B=np.maximum(B,1)
    if np.max(B-A)>10:raise ArithmeticError(('arclength bracket too wide',int(np.max(B-A))))
    sup=np.maximum(vt_cell.h[A],vt_cell.h[B-1])
    for j in range(1,int(np.max(B-A))):sup=np.maximum(sup,vt_cell.h[np.minimum(A+j,B-1)])
    # Known lower and upper inverse brackets, improved with true local speed uppers.
    phiL=I(A)*h+I(np.maximum(0.,(S0-St.at(A)).l))/I(sup)
    phiH=I(B)*h-I(np.maximum(0.,(St.at(B)-S0).l))/I(sup)
    L=np.maximum(0.,phiL.l);U=np.minimum((pi/2).h,phiH.h)
    L[0]=U[0]=0.;L[-1]=(pi/2).l;U[-1]=(pi/2).h
    if np.any(L>U):raise ArithmeticError('inconsistent angular enclosure')
    payload=out/'true-015-material-waist-angular-brackets.npz'
    np.savez_compressed(payload,n=n,phiL=L,phiH=U,P=[P.l,P.h],a=[aa.l,aa.h],S0lo=S0.l,S0hi=S0.h,Stlo=St.l,Sthi=St.h)
    summary=dict(n=n,half_cell_angle=float((h/2).h),P=[float(P.l),float(P.h)],a=[float(aa.l),float(aa.h)],S0_error=float((S0-I(S0.l)).h.max()),St_error=float((St-I(St.l)).h.max()),max_angle_width=float(up(U-L).max()),minimum_moving_speed=float(vt_cell.l.min()),maximum_moving_speed=float(vt_cell.h.max()),covered=bool(np.all(U>=L)),sha=hashlib.sha256(payload.read_bytes()).hexdigest())
    (out/'true-015-waist-brackets.json').write_text(json.dumps(summary,separators=(',',':')));print('DIRECTED ACTUAL .15 WAIST',json.dumps(summary,separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
