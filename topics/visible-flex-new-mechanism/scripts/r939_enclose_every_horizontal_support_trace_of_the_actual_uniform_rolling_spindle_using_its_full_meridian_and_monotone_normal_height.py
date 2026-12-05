"""Continuous horizontal enclosures of a true uniform receiver and its center.

The meridian is bounded on all Gauss angles. The position enclosure includes
both the integrated curvature radius and the retained positive 16-node rule on
the short joining arc. The horizontal inverse has a positive height derivative.
"""
import numpy as np
from flint import arb
import r938_enclose_the_actual_wide_waist_normal_strip_in_six_material_body_fields as ar

I=ar.I
def hull(a,b):return I(np.minimum(a.l,b.l),np.maximum(a.h,b.h))
def clip(q,a,b):return I(np.clip(q.l,a,b),np.clip(q.h,a,b))
def choose(test,a,b):return I(np.where(test,a.l,b.l),np.where(test,a.h,b.h))
def poly(c,x):
    y=I(c[-1])
    for v in c[-2::-1]:y=y*x+I(v)
    return y
def cosine(x,sine=False):
    """Taylor series with its Lagrange remainder on [-2,2]."""
    if np.max(x.absup())>2:raise ArithmeticError('Trigonometric chart too broad')
    u=x if sine else I(1.);s=u;xx=-x.sq()
    for i in range(1,16):
        k=2*i+int(sine);u=u*xx/(k*(k-1));s=s+u
    return s+I(-1.e-23,1.e-23)
def bits(a,axis=-1):return I(np.stack([x.l for x in a],axis=axis),np.stack([x.h for x in a],axis=axis))
def broad(x,lo,hi):return I(np.maximum(x.l,lo),np.maximum(np.minimum(x.h,hi),lo))


class ReceiverBounds:
    def __init__(self,receiver,pieces=65536):
        s=receiver;self.donor=s
        pi2=ar.arbI(arb.pi()/2);dx=pi2/pieces
        edges=dx*np.arange(pieces+1);ed=cosine(edges)
        self.left=-ed.l[1:];self.right=-ed.h[:-1]
        gam=I(edges.l[:-1],edges.h[1:]);c=I(np.maximum(0.,ed.l[1:]),np.minimum(1.,ed.h[:-1]))
        sn=cosine(gam,True);sine=clip(sn,0.,1.)
        # Evaluate the genuine radius and the taper polynomial only in their own
        # parts. A box straddling the old material edge contains both formulae.
        full=I(np.maximum(c.l,s.c),np.maximum(c.h,s.c));h=I(s.h)
        root=(h.sq()-(I(1)-full.sq())).sqrt()
        ra_full=I(s.S)*root/full-s.rolling
        rm_full=I(s.S)*full/root-s.rolling
        bb=I(s.b-s.rolling) if s.rolling==0. else I(s.b)-I(s.rolling)
        t=clip((c-s.c+s.width)/s.width,0.,1.)
        ra_tail=bb+I(s.width)*poly(s.IP,t)/I(np.maximum(c.l,s.c-s.width),np.maximum(c.h,s.c-s.width))
        rm_tail=bb+poly(s.P,t)
        def select(tail,hard):
            return choose(c.h<s.c,tail,choose(c.l>=s.c,hard,hull(tail,hard)))
        ra=select(ra_tail,ra_full);rm=select(rm_tail,rm_full)
        if rm.l.min()<=0 or ra.l.min()<=0:raise ArithmeticError('The strictly positive meridian summands require finer boxes')
        seg=rm*c*dx
        # Every term is nonnegative. Standard summation product bound with
        # 3*n*2^-52, larger than the binary64 Higham factor here.
        error=3*(pieces+1)*2.**-52
        xl=np.r_[0.,np.cumsum(seg.l)]
        xh=np.r_[0.,np.cumsum(seg.h)]
        x=I(np.maximum(0,ar.DOWN(xl[:-1]*(1-error))),ar.UP(xh[1:]/(1-error)))
        # Also include the actual chosen finite receiver position formula.
        lo=float(np.arcsin(s.g));end=float(np.arccos(s.c-s.width))
        span=clip(gam-lo,0.,end-lo)
        addition=I(np.zeros(pieces))
        for j,w in zip(s.qx,s.qw):
            cp=cosine(I(lo)+span*j)
            u=clip((cp-s.c+s.width)/s.width,0.,1.)
            addition=addition+w*cp*poly(s.P,u)
        gx=I(s.x0)+I(s.b)*(sine-s.g)+span*addition-I(s.rolling)*sine
        x=choose(c.l>=s.c,x,hull(x,gx))
        vals=bits([x,rm,ra])
        self.v=[vals]
        for j in range(1,pieces.bit_length()):
            d=1<<(j-1);p=self.v[-1]
            self.v.append(hull(p[:-d],p[d:]))
        self.n=pieces
        self.radii=[float(rm.l.min()),float(ra.l.min())]
        self.pos_error=float((x.h-x.l).max())
    def values(self,c):
        lo=np.clip(np.searchsorted(self.left,-c.h,side='left'),0,self.n-1)
        hi=np.clip(np.searchsorted(self.right,-c.l,side='right')-1,0,self.n-1)
        if np.any(lo>hi):raise ArithmeticError('Empty physical Gauss interval')
        length=hi-lo+1
        k=np.zeros_like(lo)
        for i in range(1,len(self.v)):k+=length>=1<<i
        shape=lo.shape+(3,)
        low=np.empty(shape);high=np.empty(shape)
        for i in np.unique(k):
            use=k==i;a=self.v[i][lo[use]];b=self.v[i][hi[use]-(1<<int(i))+1]
            v=hull(a,b);low[use]=v.l;high[use]=v.h
        return I(low,high)
    def section(self,z,cp,sp):
        dz=z-self.donor.O
        def row(q):
            nh=(I(1)-q.sq()).sqrt();c=(q.sq()+(nh*sp).sq()).sqrt()
            return nh,c,self.values(c)
        ends=[]
        for lower in (True,False):
            low=np.zeros(np.broadcast_shapes(dz.l.shape,sp.l.shape));high=np.ones_like(low)
            for _ in range(37):
                mid=(low+high)*.5;m=I(mid);v=m*row(m)[2][...,2]
                below=(v.h<dz.l) if lower else (v.l<=dz.h)
                low=np.where(below,mid,low);high=np.where(below,high,mid)
            ends.append(low if lower else high)
        m=I(*ends);nh,c,v=row(m);x,rm,ra=[v[...,i] for i in range(3)]
        tg=-sp/c;vg=-m*cp/c;F=(rm-ra)*tg*vg;G=ra+(rm-ra)*vg.sq()
        if G.l.min()<=0:
            G=I(np.maximum(G.l,np.minimum(ra.l,rm.l)),np.minimum(G.h,np.maximum(ra.h,rm.h)))
        x=choose(cp.l>0,x,choose(cp.h<0,-x,hull(-x,x)));y=ra*nh*sp
        return bits([x*cp+y*sp,-m/nh,-I(1)/(nh*nh*nh*G),-x*sp+y*cp,F/(nh*G),nh*ra*rm/G])
