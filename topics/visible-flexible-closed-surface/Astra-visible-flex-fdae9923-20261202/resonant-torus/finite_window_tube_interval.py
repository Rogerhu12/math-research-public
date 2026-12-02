"""Outward binary64 intervals on finite closed field, with interval trig inputs."""
from math import comb, factorial
import numpy as np
from mpmath import iv
from finite_twojet import splines
from fractions import Fraction as Fr
from hashlib import sha256

lo=lambda x: np.nextafter(x,-np.inf)
hi=lambda x: np.nextafter(x,np.inf)
class I:
    __array_priority__=10
    def __init__(self,a,b=None):self.a=np.asarray(a);self.b=self.a if b is None else np.asarray(b)
    def __add__(self,q):
        if not isinstance(q,I):q=I(q)
        return I(lo(self.a+q.a),hi(self.b+q.b))
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a)
    def __sub__(self,q):return self+-q
    def __rsub__(self,q):return q+-self
    def __mul__(self,q):
        if not isinstance(q,I):q=I(q)
        z=np.stack(np.broadcast_arrays(self.a*q.a,self.a*q.b,self.b*q.a,self.b*q.b))
        return I(lo(z.min(axis=0)),hi(z.max(axis=0)))
    __rmul__=__mul__
    def __truediv__(self,q):
        if not isinstance(q,I):q=I(q)
        assert np.all((q.a>0)|(q.b<0))
        return self*I(lo(1./q.b),hi(1./q.a))
    def sq(self):
        l=np.minimum(abs(self.a),abs(self.b));h=np.maximum(abs(self.a),abs(self.b))
        return I(np.where(self.a*self.b<=0,0,lo(l*l)),hi(h*h))
    def sqrt(self):
        assert np.all(self.a>=0);return I(lo(np.sqrt(self.a)),hi(np.sqrt(self.b)))
    def __getitem__(self,j):return I(self.a[j],self.b[j])

def dyad(value):return I(lo(float(value)),hi(float(value)))
def pack(entries):
    return I(lo([float(v.a) for v in entries]),hi([float(v.b) for v in entries]))
def beziers(sp,sub):
    # Each clamped native knot is an exact dyadic. De Boor and Taylor change
    # of basis are done over rational arithmetic before boxing subintervals.
    N=256;k=5
    knots=[Fr(float(x)) for x in sp.t]
    assert knots == [Fr(0)]*6+[Fr(i,N) for i in range(1,N)]+[Fr(1)]*6
    result=np.empty((3,N*sub,6,2))
    for col in range(6):
        ctrl=[Fr(float(x)) for x in sp.c[:,col]]
        nets=[];t=knots;cf=ctrl
        for deg in range(k,-1,-1):
            vals=[]
            for i in range(N):
                s=i+deg;x=Fr(i,N)
                d0=cf[s-deg:s+1]
                for depth in range(1,deg+1):
                    for j in range(deg,depth-1,-1):
                        a=(x-t[j+s-deg])/(t[j+1+s-depth]-t[j+s-deg])
                        d0[j]=(1-a)*d0[j-1]+a*d0[j]
                vals.append(d0[-1])
            nets.append(vals)
            if deg:cf=[deg*(v-u)/(t[i+deg+1]-t[i+1]) for i,(u,v) in enumerate(zip(cf,cf[1:]))];t=t[1:-1]
        for d in range(3):
            order=k-d
            for i in range(N):
                coeff=[nets[d+j][i]/(factorial(j)*N**j) for j in range(order+1)]
                for h in range(sub):
                    a=Fr(h,sub);w=Fr(1,sub)
                    translated=[sum(coeff[j]*comb(j,l)*a**(j-l)*w**l for j in range(l,order+1)) for l in range(order+1)]
                    hull=[sum(translated[l]*Fr(comb(hh,l),comb(order,l)) for l in range(hh+1)) for hh in range(order+1)]
                    result[d,i*sub+h,col]=lo(float(min(hull))),hi(float(max(hull)))
    return [I(result[j,:,:,0],result[j,:,:,1]) for j in range(3)]

def meridian(n):
    iv.dps=30; M=iv.mpf
    c,d,k=map(M,['-.5014824793677607','.7931279734076653','.06410821791077513'])
    r,z=M(17)/100,M(61)/1000
    result=[]
    for i in range(n):
        y=M([i,i+1])/n
        left=i<n//2;f=c if left else d;b=k if left else M(0)
        angle=2*iv.pi*y if left else iv.pi*(2*y-1)
        s,t=iv.sin(angle),iv.cos(angle)
        ph=iv.pi*y**2*(3-2*y)+f*s**3+b*s**3*t
        v=6*iv.pi*y*(1-y)+6*iv.pi*f*s**2*t+2*iv.pi*b*(3*s**2*t**2-s**4)
        vp=6*iv.pi*(1-2*y)+12*iv.pi**2*f*(2*s*t**2-s**3)+4*iv.pi**2*b*(6*s*t**3-10*s**3*t)
        ell=1+(iv.sqrt(v**2+M(1)/4)-4)/10
        ep=v*vp/(10*iv.sqrt(v**2+M(1)/4))
        si,co=iv.sin(ph),iv.cos(ph);dr=ell*si;dz=ell*co
        result.append((r+dr*M([0,1])/n,z+dz*M([0,1])/n,dr,dz,ep*si+ell*v*co,ep*co-ell*v*si))
        r+=dr/n;z+=dz/n
    return [pack(v)[:,None] for v in zip(*result)]

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm2(a):return sum(x.sq() for x in a)
def scale(a,c):return tuple(x*c for x in a)
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def cross(a,b):return tuple(a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3] for j in range(3))
def rot(a):return (-a[1],a[0],I(0.))
def vals(a):return float(np.min(a.a)),float(np.max(a.b))

def audit(nang,sub,report,inner_window_jet_bounds=None):
    sp=splines(256)
    assert sha256(sp.c.astype('<f8').tobytes()).hexdigest()=='bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411'
    n=256*sub
    B=beziers(sp,sub);r,z,r1,z1,r2,z2=meridian(n)
    q=dyad(Fr(9,20000)); T=dyad(Fr(253,2000))
    diag=norm2
    th=[iv.mpf([i,i+1])*iv.pi/(3*nang) for i in range(nang)]
    trig={}
    for fq in [3,6]:
        for j in range(3):
            domain=[fq*t+j*iv.pi/2 for t in th]
            trig[fq,j]=pack([iv.cos(v) for v in domain])[None,:],pack([iv.sin(v) for v in domain])[None,:]
    def jet(a,b):
        base=[(r,z),(r1,z1),(r2,z2)][a]
        v=[base[0],I(0.),base[1]] if not b else [I(0.),I(0.),I(0.)]
        for m in range(2):
            f=(m+1)*3;c,s=trig[f,b];p=(q if m==0 else q*q)*f**b
            for j,cs in enumerate([c,s,c]):v[j]=v[j]+B[a][:,3*m+j,None]*p*cs
        return tuple(v)
    x=jet(0,0);v=jet(1,0);w=plus(jet(0,1),rot(x))
    a=jet(2,0);b=plus(jet(1,1),rot(v));c=plus(plus(jet(0,2),scale(rot(jet(0,1)),2)),rot(rot(x)))
    if inner_window_jet_bounds is not None:
        # Every physical horizontal component of these jet errors is bounded
        # in every rotated orthonormal frame. The correction vanishes for y>=.4.
        active=(np.arange(n)<(2*n+4)//5)[:,None]
        def enlarge(jet,bound):
            h=np.where(active,hi(float(bound)),0.)
            err=I(-h,h)
            return jet[0]+err,jet[1]+err,jet[2]
        x,v,w,a,b,c=[enlarge(j,h) for j,h in zip((x,v,w,a,b,c),inner_window_jet_bounds)]
    cr=cross(v,w);area2=norm2(cr);area=area2.sqrt();no=tuple(xx/area for xx in cr)
    E=norm2(v);F=dot(v,w);G=norm2(w)
    A=dot(no,a);Bv=dot(no,b);C=dot(no,c)
    D2=norm2(x)
    if inner_window_jet_bounds is not None:
        # Isolate the two radius-.004 marker balls at cylinder mid-height.
        assert Fr(float(x[2].a.min())) > Fr(7,1000)
        assert Fr(float(x[0].a[-1].min())) > Fr(2,5)
        print('shell height lower',x[2].a.min(),'outer rim native radial lower',x[0].a[-1].min(),flush=True)
    print('D bound',2*D2.sqrt().b.max(),'area',area.a.min(),flush=True)
    alpha=(G*Bv-F*C)/area2;beta=(E*C-F*Bv)/area2
    for sign in [-1,1]:
        s=sign*T
        # det(I-s II) via area^2, avoiding dependency in EG-F^2.
        det=area2-s*(E*C+G*A-2*F*Bv)+s.sq()*(A*C-Bv.sq())
        Q=plus(x,scale(no,s));W=plus(scale(w,1-s*beta),scale(v,-s*alpha))
        radius2=norm2(Q[:2]); h=Q[2]
        eta=(Q[0]*W[1]-Q[1]*W[0]);sgnz=-dot(no[:2],Q[:2]);sgnr=no[2]
        print('end',sign,'PD',vals(E-s*A)[0],vals(det)[0],'azimuth',vals(eta)[0],'R',vals(radius2.sqrt()),'z',vals(h),flush=True)
        # At a global height maximum the normal is vertical. All cells in which
        # its physical radial component can vanish have n_z>0, giving outward
        # orientation on the connected embedded end.
        assert Q[0].a.min()>0
        could_turn=(sgnz.a<=0)&(sgnz.b>=0)
        assert sgnr.a[could_turn].min()>0
        print('native radial lower',Q[0].a.min(),'turn n_z lower',sgnr.a[could_turn].min(),flush=True)
        if report:report(sign,radius2.sqrt(),h,sgnr,sgnz,eta)
        assert (E-s*A).a.min()>0 and det.a.min()>0 and eta.a.min()>0 and h.a.min()>0
    assert Fr(float(D2.b.max())) < (Fr(631,1000))**2  # D<1.262

if __name__=='__main__':
    import sys
    audit(int(sys.argv[1]),int(sys.argv[2]),None)
