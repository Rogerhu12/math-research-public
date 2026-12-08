"""Actual differentiated optical coefficient on the two R580 turning shoulders."""
import argparse
import json
from pathlib import Path

import numpy as np

from nonlinear_optical_root_mass import cuts, hi, low, mag
from r508_material_scalar import Ball, Scalar
from r508_material_inner import J
from material_positive_poisson import intersect


class Jet:
    """Normalized bivariate coefficients in the order 1, t, a, tt, ta, aa."""
    def __init__(self, x, t=0., a=0., tt=0., ta=0., aa=0.):
        self.c = [z if isinstance(z, Ball) else Ball(z) for z in (x,t,a,tt,ta,aa)]

    @classmethod
    def cast(cls, x):
        return x if isinstance(x, cls) else cls(x)

    def __add__(self, x):
        return Jet(*[a+b for a,b in zip(self.c,self.cast(x).c)])

    __radd__ = __add__

    def __neg__(self):
        return Jet(*[-a for a in self.c])

    def __sub__(self, x):
        return self + (-self.cast(x))

    def __rsub__(self, x):
        return self.cast(x) - self

    def __mul__(self, x):
        f,ft,fa,ftt,fta,faa = self.c
        g,gt,ga,gtt,gta,gaa = self.cast(x).c
        return Jet(f*g, f*gt+ft*g, f*ga+fa*g, f*gtt+ft*gt+ftt*g,
                   f*gta+ft*ga+fa*gt+fta*g, f*gaa+fa*ga+faa*g)

    __rmul__ = __mul__

    def compose(self, base, first, second):
        _,t,a,tt,ta,aa = self.c
        return Jet(base,first*t,first*a,first*tt+second*t*t,
                   first*ta+2*second*t*a,first*aa+second*a*a)

    def recip(self):
        v = self.c[0].recip()
        return self.compose(v,-v*v,v*v*v)

    def sqrt(self):
        v = self.c[0].sqrt()
        g = v.recip()
        return self.compose(v,g/2,-g*g*g/8)

    def __truediv__(self,x):
        return self*self.cast(x).recip()

    def dt(self):
        _,t,_,tt,ta,_=self.c
        return Jet(t,2*tt,ta)

    def da(self):
        _,_,a,_,ta,aa=self.c
        return Jet(a,ta,2*aa)


def close_cell(V,w,u,k,out,side,t,external=None,*,profile=None):
    # Undivided physical derivatives; a radius is positive at both ends.
    sv,sp,sa,srr,sra,saa=(
        (3.266e-10,8.029e-9,1.400e-9,1.37955e-6,3.4063e-7,7.3185e-8),
        (3.266e-10,4.557e-9,8.8970e-10,2.84563e-7,1.23115e-7,3.0521e-8))[side]
    if external is not None:
        sv,sp,sa,srr,sra,saa=(3.266e-10,8.844e-9,1.400e-9,1.37955e-6,3.42514e-7,7.3185e-8)
    degree,point_norm,control,kappa_bound=72,7.,2.483e-7,4.506e-11
    if profile is not None:
        root_boxes,band,degree,point_norm,control,kappa_bound=profile
        sv,sp,sa,srr,sra,saa=root_boxes[side] if external is None else band
    W0=w.a[0]; U0=u.a[0]
    p=mag(W0*sp); a=mag(W0*sa)
    pp=mag(W0*W0*srr)+mag(U0)*p
    pa=mag(W0*W0*sra)+mag(U0)*a
    aa=mag(W0*W0*saa)+mag(U0)*p
    if external is not None and external['on']:
        x=control; width=.00342
        sv+=x*width**2*2.32; p+=x*width*2.32; a+=x*width**2*.789
        pp+=x*2.32; pa+=x*width*.789; aa+=x*width**2*3.14
    # The six published prices are externally rounded. Inflate all subsequent
    # binary64 positive operations before adding these radii to directed Balls.
    errors={0:[sv,a,aa,degree*aa,degree**2*aa],1:[p,pa,degree*pa,degree**2*pa],
            2:[pp,degree*pp,degree**2*pp],3:[0.,0.],4:[0.]}
    def derivative(i,j):
        if i+j>4: raise ValueError('unsupported background derivative')
        raw=V[j][i].a[0] if i<3 else V[j][2].a[i-2]*(1 if i==3 else 2)
        return raw+Ball(0.,errors[i][j]*(1+1e-12)+1e-16)
    def jt(i,j):
        return J(derivative(i,j),derivative(i+1,j),derivative(i+2,j)/2)
    def residual():
        v,p,a,pp,pa,aa=[jt(i,j) for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
        w2=w*w
        W=2*v-(p*p+a*a)/w2
        S=(pp-u*p)/w2-1; M=(pa-u*a)/w2; C=(aa+u*p)/w2-1
        W.a[0]=intersect(W.a[0],.627,7.04)
        C.a[0]=intersect(C.a[0],-51,-.385)
        sw=W.sqrt()
        f=(w2*(S*C-M*M)-k*W)/(W*sw)
        # Independent original/current copies of the frozen numerator,
        # denominator and raw profile are enclosed by the same background balls.
        frozen=(w2*sw/(4*v*v))*(C/C)
        frozen=frozen*J(Ball(0.,2),Ball(0.,2.238),Ball(0.,2000))
        return f,frozen,low((-C/(W*sw)).a[0])
    for n in (3,4):
        f,h,mass=residual()
        if mass<=0: raise ValueError(('elliptic projected mass',mass))
        p=(n-2)*(mag(f.a[n-2])+kappa_bound*mag(h.a[n-2]))*point_norm/mass
        p=p*(1+1e-12)+1e-14
        errors[n][0]=p
        if n==3:errors[n][1]=degree*p
        name='scalarTime'+str(n)
        out[name]=max(out.get(name,0.),p)
        out['massLower']=min(out.get('massLower',1e100),mass)
    def bi(i,j):
        return Jet(derivative(i,j),derivative(i+1,j),derivative(i,j+1),
                   derivative(i+2,j)/2,derivative(i+1,j+1),derivative(i,j+2)/2)
    def radial(v): return Jet(v.a[0],v.a[1],0.,v.a[2])
    w,u,k=map(radial,(w,u,k))
    v,p,a,pp,pa,aa=[bi(i,j) for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
    w2=w*w
    W=2*v-(p*p+a*a)/w2; W.c[0]=intersect(W.c[0],.627,7.04); sw=W.sqrt()
    S=(pp-u*p)/w2-1; M=(pa-u*a)/w2; C=(aa+u*p)/w2-1
    C.c[0]=intersect(C.c[0],-51,-.385)
    det=S*C-M*M; F=det-k*W/w2; Q=-w*C/sw; speed=-M/C
    Wtheta=-2*(p*M+a*C); la=-Wtheta/(2*W)
    L=(la.da()+la*la-(Q.da()/Q)*la)/(Q*Q)
    H=u*S/C+p*F/(C*W); g=2*p*det/(C*W)-u
    volume=w*w*w*(2*k/(w2*sw)+3*F/(W*sw))/Q
    B=-(g.dt()+speed*g.da())/2-g*g/4-H*g/2-k*L+volume
    zup=np.sqrt(max(0.,hi(-k.c[0])))*(1+1e-12)+1e-13
    tilt=Ball(0.,zup)/Q.c[0]+speed.c[0]
    for name,v in [('B',B.c[0]),('DuB',B.c[1]+tilt*B.c[2]),
                   ('H',H.c[0]),('DuH',H.c[1]+tilt*H.c[2])]:
        out[name]=max(out.get(name,0.),mag(v)*(1+1e-12)+1e-13)
    if external is not None:
        return H,B,tilt
    # Positive integral through the two shoulders. A pure metric interval
    # touching two background panels is counted once for each panel.
    l=max(.000019,low(t)); r=hi(t)
    if l<r:
        price=mag(B.c[1]+tilt*B.c[2])*(r-l)/(2*l)
        out['integratedDuBOverQ']=((out.get('integratedDuBOverQ',0.)+price)
                                  *(1+1e-12)+1e-13)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('data',type=Path);parser.add_argument('metric',type=Path)
    parser.add_argument('side',type=int,choices=(0,1));parser.add_argument('--angles',type=int,default=512)
    args=parser.parse_args()
    Z=Scalar(args.data/'meta.json',args.data/'jets.bin')
    rows=json.loads(args.metric.read_text())[args.side]
    print(json.dumps(cuts(Z,rows,args.side,args.angles,observer=close_cell),sort_keys=True))
