"""Direct frozen-section support data without tabulated meridian interpolation."""
from math import comb
import numpy as np
from flint import arb
import r939_enclose_every_horizontal_support_trace_of_the_actual_uniform_rolling_spindle_using_its_full_meridian_and_monotone_normal_height as u
I=u.I;ar=u.ar

class Points:
    def __init__(self,s):
        self.s=s;self.h=arb(float(s.h));self.S=arb(float(s.S));self.r=arb(float(s.rolling))
        self.b=arb(float(s.b));self.g=arb(float(s.g));self.cg=arb(float(s.c));self.d=arb(float(s.width))
        self.P=[arb(float(x)) for x in s.P]
        self.c0=self.cg-self.d;self.lo=self.g.asin();self.end=self.c0.acos()
        ratio=self.h*self.h
        self.ratio=[arb(1)/2]
        for j in range(1,68):self.ratio.append(self.ratio[-1]*(2*j-1)/(2*j+2))
        self.coeff=[arb(0) for _ in range(len(self.P)+1)]
        for j,p in enumerate(self.P):
            for k in range(j+1):self.coeff[1+k]+=p*comb(j,k)*(-self.c0)**(j-k)/self.d**j
        self.initial=self.primitive(self.lo);self.endval=self.primitive(self.end)-self.initial
        self.x0=(self.S*self.elliptic(arb(float(s.v)))).union(arb(float(s.x0)))
        self.lo_float=arb(float(np.arcsin(s.g)));self.end_float=arb(float(np.arccos(s.c-s.width)))
        self.finite_end=self.finite(self.end_float-self.lo_float)
    def elliptic(self,v):
        sn=v.sin();cs=v.cos();moment=v;val=v;power=arb(1)
        for j,coef in enumerate(self.ratio,1):
            moment=((2*j-1)*moment-sn**(2*j-1)*cs)/(2*j)
            power*=self.h*self.h;val-=coef*power*moment
        tail=v*power*self.h**2/(1-self.h**2)
        return (val-tail).union(val)
    def primitive(self,g):
        sn=g.sin();cs=g.cos();A=[g,sn]
        for j in range(2,len(self.coeff)):A.append((cs**(j-1)*sn+(j-1)*A[j-2])/j)
        return sum((c*p for c,p in zip(self.coeff,A)),arb(0))
    def finite(self,s):
        val=arb(0)
        for t,w in zip(self.s.qx,self.s.qw):
            cp=(self.lo_float+s*arb(float(t))).cos()
            x=((cp-self.c0)/self.d).max(arb(0)).min(arb(1))
            p=arb(0)
            for b in reversed(self.P):p=p*x+b
            val+=arb(float(w))*p*cp
        return s*val
    def radius(self,c):
        s=self.s;full=I(np.maximum(c.l,s.c),np.maximum(c.h,s.c))
        root=(I(s.h).sq()-1+full.sq()).sqrt()
        r1=I(s.S)*root/full-s.rolling;m1=I(s.S)*full/root-s.rolling
        x=u.clip((c-s.c+s.width)/s.width,0.,1.)
        ra=I(s.b)-s.rolling+I(s.width)*u.poly(s.IP,x)/I(np.maximum(c.l,s.c-s.width),np.maximum(c.h,s.c-s.width))
        rm=I(s.b)-s.rolling+u.poly(s.P,x)
        def combine(a,b):return u.choose(c.h<s.c,a,u.choose(c.l>=s.c,b,u.hull(a,b)))
        return combine(ra,r1),combine(rm,m1)
    def position(self,a,b):
        # The positive radius makes the exact axial position monotone in
        # gamma. The finite taper-form evaluation is enclosed on the whole
        # (small) gamma interval, without a monotonicity assumption on it.
        s=self.s;lo=max(0.,float(a));hi=min(1.,float(b));out=None
        def store(q):
            nonlocal out
            out=q if out is None else out.union(q)
        if hi>=s.c:
            vals=[]
            for c in (max(lo,s.c),hi):
                sn=((1-arb(c)**2).max(arb(0))).sqrt()
                v=(sn/self.h).min(arb(1)).asin()
                vals.append(self.S*self.elliptic(v)-self.r*sn)
            store(vals[0].union(vals[1]))
        if lo<=s.c:
            ca=arb(lo);cb=arb(min(s.c,hi))
            for c in (ca,cb):
                sn=(1-c*c).sqrt();ga=c.acos()
                if c<self.c0:term=self.endval
                elif c>=self.c0:term=self.primitive(ga)-self.initial
                else:term=self.endval.union(self.primitive(ga)-self.initial)
                store(self.x0+self.b*(sn-self.g)+term-self.r*sn)
            ga=cb.acos().union(ca.acos());sn=(1-ca*ca).sqrt().union((1-cb*cb).sqrt())
            span=(ga-self.lo_float).max(arb(0)).min(self.end_float-self.lo_float)
            term=self.finite_end if cb<self.c0 else self.finite(span)
            store(self.x0+self.b*(sn-self.g)+term-self.r*sn)
        return ar.arbI(out)
    def section(self,z,cp,sp):
        dz=z-self.s.O;ends=[]
        def row(m):
            nh=(I(1)-m.sq()).sqrt();c=(m.sq()+(nh*sp).sq()).sqrt()
            c=u.clip(c,0.,1.);ra,rm=self.radius(c)
            return nh,c,ra,rm
        for side in (0,1):
            lo=np.zeros(cp.l.shape);hi=np.ones_like(lo)
            for k in range(54):
                mid=(lo+hi)*.5;v=I(mid)*row(I(mid))[2]
                low=(v.h<dz.l) if side==0 else (v.l<=dz.h)
                lo=np.where(low,mid,lo);hi=np.where(low,hi,mid)
            ends.append(lo if side==0 else hi)
        m=I(*ends);nh,c,ra,rm=row(m)
        xx=[self.position(a,b) for a,b in zip(c.l,c.h)]
        x=I(np.array([v.l for v in xx]),np.array([v.h for v in xx]))
        x=u.choose(cp.l>0,x,u.choose(cp.h<0,-x,u.hull(x,-x)))
        y=ra*nh*sp;tg=-sp/c;vg=-m*cp/c;G=ra+(rm-ra)*vg.sq()
        G=I(np.maximum(G.l,np.minimum(ra.l,rm.l)),np.minimum(G.h,np.maximum(ra.h,rm.h)))
        return u.bits([x*cp+y*sp,-m/nh,-I(1)/(nh*nh*nh*G),-x*sp+y*cp,(rm-ra)*tg*vg/(nh*G),nh*ra*rm/G])
