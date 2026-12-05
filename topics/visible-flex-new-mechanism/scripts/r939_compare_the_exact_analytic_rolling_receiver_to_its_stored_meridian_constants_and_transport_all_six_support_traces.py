"""Outward perturbation between the analytic true spindle meridian and its binary parameters.

The old six slots may be enclosures of formal nominal jets. Their meridian and
parallel radii, inverse heights and support positions are compared explicitly
to the analytic smooth donor. The arithmetic tracks correlated differences.
"""
import numpy as np
from flint import arb
import r939_enclose_the_spindle_position_and_radius_at_a_prescribed_frozen_normal_by_direct_gauss_inversion_and_cosine_power_primitives as pts

u=pts.u;I=u.I;ar=u.ar

def iv(x):return x if isinstance(x,I) else I(x)
def norm(x):return I(iv(x).absup())
def upper(x):return float(np.max(iv(x).h))
def errinterval(err):return I(-iv(err).h,iv(err).h)
def enclose(a):return ar.arbI(a)
def piq(x):return arb(float(x))

class Delta:
    """Nominal value enclosure and an enclosure of signed new minus nominal."""
    def __init__(self,base,delta=0.):
        self.b=iv(base);self.d=iv(delta)
    def __neg__(self):return Delta(-self.b,-self.d)
    def __add__(self,t):
        t=asdelta(t);return Delta(self.b+t.b,self.d+t.d)
    __radd__=__add__
    def __sub__(self,t):return self+(-asdelta(t))
    def __rsub__(self,t):return asdelta(t)+(-self)
    def __mul__(self,t):
        t=asdelta(t)
        return Delta(self.b*t.b,self.b*t.d+self.d*(t.b+t.d))
    __rmul__=__mul__
    def inv(self):
        if np.any(self.b.l*(self.b.h)<=0) or np.any((self.b+self.d).l*(self.b+self.d).h<=0):
            raise ArithmeticError('A divisor in the transported two-jet needs a tighter parameter box')
        return Delta(I(1)/self.b,-self.d/(self.b*(self.b+self.d)))
    def __truediv__(self,t):return self*asdelta(t).inv()
    def __rtruediv__(self,t):return asdelta(t)*self.inv()
    def sq(self):return Delta(self.b.sq(),self.d*(2*self.b+self.d))
    def sqrt(self):return Delta(self.b.sqrt(),self.d/(self.b.sqrt()+(self.b+self.d).sqrt()))


def asdelta(x):return x if isinstance(x,Delta) else Delta(x)

def positive(v,lower):
    if np.any(v.b.h<lower):raise ArithmeticError('A known positive quantity disagrees with its enclosure')
    v.b=I(np.maximum(v.b.l,lower),v.b.h)
    return v

def polyval(c,t):
    y=0
    for k in reversed(c):y=y*t+k
    return y

class TrueCap:
    def __init__(self,s,table):
        self.s=s;self.old=table;self.points=pts.Points(s)
        S,h,H,v,w=[piq(q) for q in (s.S,s.h,s.H,s.v,s.width)]
        G=h*v.sin();C=(1-G**2).sqrt();a0=S*h*v.cos();A=h*h-1
        root=(A+C*C).sqrt();R=S*C/root;Rp=S*A/root**3;Rpp=-3*S*A*C/root**5
        b=(a0-w*(R/2-w*Rp/7+5*w*w*Rpp/168))/(C-w/2)
        P=[arb(0) for _ in range(8)]
        for j,alpha in enumerate((0,0,0,10,-15,6)):
            for k,vv in enumerate((R-w*Rp+w*w*Rpp/2-b,w*Rp-w*w*Rpp,w*w*Rpp/2)):
                P[j+k]+=alpha*vv
        IP=[arb(0)]+[p/(i+1) for i,p in enumerate(P)]
        def padded(a,b):
            from itertools import zip_longest
            return sum(abs(x-y) for x,y in zip_longest(a,map(piq,b),fillvalue=arb(0)))
        dc=abs(C-piq(s.c));db=abs(b-piq(s.b))
        dP=padded(P,s.P);dIP=padded(IP,s.IP)
        dO=abs(H-S*h-piq(s.O))
        T=R+w*abs(Rp)+w*w*abs(Rpp)/2
        # On the added interval, chi'<=15/8 in its normalized parameter.
        # On the hard part, the denominator in Rm is at least its endpoint root.
        lip_m=(arb(15)/8*(T-b)/w+abs(Rp)+w*abs(Rpp)).max(abs(Rp))+1
        # Ra'= (Rm-Ra)/c, and Ra is constant for c<=C-w.
        maxr=T.max(S/h).max(S*h)+1
        lip_a=2*maxr/(C-w-dc)
        # Shift the splice at most dc. For the comparison on the shifted taper
        # the two normalized t's are identical; on the hard branch include
        # the hard derivative. IP/tail denominator is bounded below by C-w-dc.
        den=C-w-dc
        dm=db+dP+2*lip_m*dc
        da=db+w*dIP/den+2*lip_a*dc+w*maxr*dc/den**2
        # Nominal x is chosen using the exact cosine-power primitive contained
        # in every position enclosure. Its material elliptic anchor is exact
        # at v; true and nominal normal angles at that anchor differ by dg/den.
        dg=abs(G-piq(s.g));lo=G.asin();oldlo=piq(s.g).asin()
        mismatch=abs(lo-oldlo)
        # In a potential hard/taper branch mismatch move to a common endpoint
        # with |d gamma/dc|<=1/g. The center constant spherical pieces have
        # matching position from the same lower true primitive.
        dx=arb(2)*dm+4*maxr*(mismatch+dc/G)+db*2+maxr*dg
        self.err={k:enclose(val) for k,val in dict(dc=dc,db=db,dP=dP,dIP=dIP,dO=dO,
            Rm=dm,Ra=da,x=dx,lip_m=lip_m,lip_a=lip_a,maxr=maxr).items()}
        if not (b-piq(s.rolling)>arb('.2885') and T<arb('1.51')+1):raise ArithmeticError('The true receiver radius floor changed')
        self.floor=.2885
    def bundle(self,z,cp,sp,data=None):
        a=asdelta(cp);b=asdelta(sp)
        raw=self.old(z,a.b,b.b) if data is None else data
        h,p,k,t,bt,rho=[raw[...,i] for i in range(6)]
        # Nominal m and its formal radii are evaluated at the old support.
        m=-p/(I(1)+p.sq()).sqrt()
        nh=(I(1)-m.sq()).sqrt();c=(m.sq()+(nh*b.b).sq()).sqrt()
        R,M=self.points.radius(u.clip(c,0,1))
        er=self.err
        # |dc/dphi|<=1 at fixed m. An analytic true inverse has Z_m>=floor.
        angle=2*(a.d.sq()+b.d.sq()).sqrt()
        dm=(er['dO']+3*er['Ra']+er['lip_a']*norm(angle))/self.floor
        mm=Delta(m,errinterval(dm));nh1=(1-mm.sq()).sqrt()
        cc=(mm.sq()+(nh1*b).sq()).sqrt()
        dR=er['Ra']+er['lip_a']*norm(cc.d);dM=er['Rm']+er['lip_m']*norm(cc.d)
        rr=Delta(R,errinterval(dR));mr=Delta(M,errinterval(dM))
        e=-b/cc;v=-mm*a/cc
        G=positive(rr+(mr-rr)*v.sq(),self.floor)
        nhlow=float((nh+nh1.d).l.min())
        if nhlow<.65:raise ArithmeticError('The used center cut lost its normal latitude margin')
        xy=er['x']+er['Ra']+er['maxr']*(norm(angle)+dm/nhlow)
        ds=xy+I(1.50)*norm(angle)
        vals=[Delta(h,errinterval(ds)),(-mm/nh1),-1/(nh1*nh1*nh1*G),
              Delta(t,errinterval(ds)),(mr-rr)*e*v/(nh1*G),nh1*rr*mr/G]
        for val,base in zip(vals,(h,p,k,t,bt,rho)):val.b=base
        return vals
