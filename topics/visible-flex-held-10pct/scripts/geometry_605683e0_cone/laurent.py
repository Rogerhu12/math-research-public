"""Exact Laurent cancellation for the first fundamental form of the ruled continuation."""
from fractions import Fraction as Q
import json
from pathlib import Path
import numpy as np
NATIVE=1591
class Poly:
    # Fourier coefficients have Gaussian integer numerators and a common power-of-two denominator.
    def __init__(self, re, im, den):
        self.a=np.array(re,dtype=object);self.b=np.array(im,dtype=object);self.den=den;self.degree=len(self.a)//2
    @classmethod
    def trig(cls,cs,ks,sine=False):
        ks=list(map(int,ks));vs=[Q(float(x))/(2 if k else 1) for x,k in zip(cs,ks)]
        den=max(x.denominator for x in vs);K=max(ks)
        a=[0]*(2*K+1);b=a.copy()
        for x,k in zip(vs,ks):
            g=(den*x).numerator
            if sine: b[K+k]=-g;b[K-k]=g
            else:a[K+k]=a[K-k]=g
        return cls(a,b,den)
    @classmethod
    def scalar(cls,q):
        x=Q(q);return cls([x.numerator],[0],x.denominator)
    def extend(self,n):
        assert n>=self.degree
        z=np.array([0]*(n-self.degree),dtype=object)
        return np.concatenate((z,self.a,z)),np.concatenate((z,self.b,z))
    def __add__(self,w):
        n=max(self.degree,w.degree);a,b=self.extend(n);c,d=w.extend(n)
        den=max(self.den,w.den);assert den%self.den==den%w.den==0
        s=np.array([den//self.den],dtype=object);t=np.array([den//w.den],dtype=object)
        return Poly(a*s+c*t,b*s+d*t,den)
    def __neg__(self):return Poly(-self.a,-self.b,self.den)
    def __sub__(self,w):return self+(-w)
    def __mul__(self,w):
        c=np.convolve
        return Poly(c(self.a,w.a)-c(self.b,w.b),c(self.a,w.b)+c(self.b,w.a),self.den*w.den)
    def derivative(self):
        f=np.arange(-self.degree,self.degree+1,dtype=object)
        return Poly(-self.b*f,self.a*f,self.den)
    def l1(self):
        return Q(sum(abs(x)for x in self.a)+sum(abs(x)for x in self.b),self.den)
    def lower(self):
        return 2*Q(int(self.a[self.degree]),self.den)-self.l1()

def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),Poly.scalar(0))
def run(tens,material):
    f=tens['jets'];odd=tens['odd'];even=np.r_[0,tens['even']]
    def vec(k):
        return [Poly.trig(f[k,:32,NATIVE],odd),Poly.trig(f[k,32:64,NATIVE],odd,True),Poly.trig(f[k,64:,NATIVE],even)]
    q=vec(0);qp=[v.derivative()for v in q];qpp=[v.derivative()for v in qp];v=vec(1)
    L=dot(qp,qp);C=L*dot(v,v)-dot(qp,v)*dot(qp,v)
    N=L*dot(qpp,v)-dot(qpp,qp)*dot(v,qp)
    rho=Poly.trig([1.,-material['E0']],[0,2]); w=Q(material['w']);r0=Q(material['r0'])
    strip2=1+w*w
    d1=L-rho*rho*Poly.scalar(r0*r0)
    theta_s=Poly.trig([-.5*material['E1']],[2],sine=True)
    tang=dot(qp,v)-rho*theta_s*Poly.scalar(r0*r0)
    normal=C-L*Poly.scalar(Q(material['lam'])**2)
    d2=N*N*Poly.scalar(strip2)-rho*rho*C*L*L
    A=N.lower();B=C.lower();ll=L.lower()
    assert A>Q(1,100) and B>Q(1,10) and ll>Q(1,10)
    # Strict lower bounds for denom at given data. Rounding of material numerical
    # endpoints is paid below. Both k and ap are positive.
    ss2=Q(34,100); ap=Q(99,100)
    assert ll>ss2*ss2 and (1-Q(material['E0']))*r0>ss2
    assert (1-Q(material['E0']))**2>ap*ap*strip2
    speed=d1.l1()/(2*ss2)
    # On the plateau lambda=|strip*r_s|, and the native ray velocity satisfies
    # |u_s| <= (|r0*theta_s|+lambda/c)/a < 5 once c>.7 has been enclosed.
    tangent_error=tang.l1()/ss2+Q(1,100)*speed/ss2+5*speed
    transverse_error=normal.l1()/ll  # lambda + |q'×V|/|q'| > 1
    return dict(seam_D1_abs=float(tangent_error+transverse_error)+1e-12,L_min=float(ll),C_min=float(B),N_min=float(A),speed2_l1=float(d1.l1()),
                kg2_num_l1=float(d2.l1()),speed_abs=float(d1.l1()/(2*ss2))+1e-13,
                kg_scaled_abs=float(d2.l1()/(strip2*B*ll*ll*ap))+1e-13)
if __name__=='__main__':
 import sys
 with np.load(sys.argv[1]) as t:ans=run(t,json.load(open(sys.argv[2]))['material'])
 print(json.dumps(ans,indent=2))
