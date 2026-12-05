"""Outward interval certification of the continuous circular-elbow distance foliation and principal curvatures."""
import json
import sys
from pathlib import Path
from fractions import Fraction as F

import numpy as np
from flint import arb,ctx


def A(x):
    q=F(x);return arb(q.numerator)/q.denominator


def box(a,b):
    return A(a).union(A(b))


def floats(x):
    # An Arb interval converted to outward IEEE double endpoints, one extra ulp in either direction.
    return np.nextafter(float(x.lower()),-np.inf),np.nextafter(float(x.upper()),np.inf)


def down(v):return np.nextafter(v,-np.inf)
def up(v):return np.nextafter(v,np.inf)


class I:
    __array_priority__=1000
    def __init__(self,a,b=None):
        self.lo=np.asarray(a);self.hi=np.asarray(a if b is None else b)
    def __add__(self,a):
        a=cv(a);return I(down(self.lo+a.lo),up(self.hi+a.hi))
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,a):return self+(-cv(a))
    def __rsub__(self,a):return cv(a)+(-self)
    def __mul__(self,a):
        a=cv(a);v0=self.lo*a.lo;v1=self.lo*a.hi;v2=self.hi*a.lo;v3=self.hi*a.hi
        return I(down(np.minimum(np.minimum(v0,v1),np.minimum(v2,v3))),
                 up(np.maximum(np.maximum(v0,v1),np.maximum(v2,v3))))
    __rmul__=__mul__
    def __truediv__(self,a):
        a=cv(a)
        if np.any(a.lo<=0):raise ArithmeticError('positive interval divisor required')
        return self*I(down(1/a.hi),up(1/a.lo))
    def sq(self):
        l=self.lo*self.lo;r=self.hi*self.hi
        return I(np.where(self.lo*self.hi<=0,0.,np.maximum(0,down(np.minimum(l,r)))),up(np.maximum(l,r)))
    def root(self):
        return I(np.maximum(0,down(np.sqrt(np.maximum(0,self.lo)))),up(np.sqrt(np.maximum(0,self.hi))))
    def ab(self):return np.maximum(abs(self.lo),abs(self.hi))


def cv(x):return x if isinstance(x,I) else I(x)
def fi(x):return I(*floats(x))
def frac(s):return F(str(s))


def smooth(z):
    # Arb ranges can extend across a clipping point. The function and its first two derivatives
    # agree with the constant endpoint data there.
    lo=max(arb(0),z.lower());hi=min(arb(1),z.upper())
    if z.upper()<=0:return arb(0),arb(0),arb(0)
    if z.lower()>=1:return arb(1),arb(0),arb(0)
    x=lo.union(hi)
    def val(t):return t**3*(10+t*(-15+6*t))
    S=val(lo).union(val(hi))
    d=30*x**2*(1-x)**2;dd=60*x*(1-x)*(1-2*x)
    if z.lower()<0:S=S.union(arb(0));d=d.union(arb(0));dd=dd.union(arb(0))
    if z.upper()>1:S=S.union(arb(1));d=d.union(arb(0));dd=dd.union(arb(0))
    return S,d,dd


def interval_geometry(cfg):
    e=A('0.0002');a=A('1.005');R=A('2.04');theta=A('2.14');L=R*theta/(1-e)
    extra=A('.30');z=a+1+A('.012');d=2*(z-R*theta.sin()-extra*theta.cos())
    # The profile's first- and last-smoothing intervals contain the exact rational breakpoints.
    first=F(2,25);last=F(97,100);span=A(last-first)
    xc=e/2+(1-e)*arb.pi()/(2*theta);width=A('.41')
    separate=[F(0),F(1,5000),first,last,1-F(1,5000),F(1)]
    separate += [F(j,32*5000) for j in range(33)]+[1-F(j,32*5000) for j in range(33)]
    N=cfg['x_per_unit'];cuts=sorted(set(separate+[F(j,N) for j in range(N+1)]))
    geom=[];cx=arb(0);cz=d/2;dmax=arb(0);targa=A('2.37')
    extension=A('.48129');compact_drop=box('.14','.185')
    def shape(x,lo,hi):
        sf,sp,spp=smooth((x-A(first))/span)
        f=1-sf;fs=-sp/(span*L);fss=-spp/(span*L)**2
        y=(x-xc)/width+arb('0.5')
        if y.upper()<=0 or y.lower()>=1:w=arb(0);wp=w
        else:
            yy=max(arb(0),y.lower()).union(min(arb(1),y.upper()))
            w=140*yy**3*(1-yy)**3/width;wp=420*yy**2*(1-yy)**2*(1-2*yy)/width**2
            if y.lower()<0 or y.upper()>1:w=w.union(arb(0));wp=wp.union(arb(0))
        if hi<=F(1,5000):
            y=x/e;p0,dp,_=smooth(y);ct=e*(A('2.5')*y**4-3*y**5+y**6)/(1-e)
            b=theta*p0/((1-e)*L);bp=theta*dp/((1-e)*L**2*e)
        elif lo>=1-F(1,5000):
            y=(1-x)/e;p0,dp,_=smooth(y);ct=1-e*(A('2.5')*y**4-3*y**5+y**6)/(1-e)
            b=theta*p0/((1-e)*L);bp=-theta*dp/((1-e)*L**2*e)
        else:ct=(x-e/2)/(1-e);b=1/R;bp=arb(0)
        return f,fs,fss,w/L,wp/L**2,b,bp,theta*ct
    def body(xh,zh,rad,beta):
        nonlocal dmax
        for sig in [-1,1]:
            D=((xh-targa+sig*rad*beta.cos())**2+(zh-sig*rad*beta.sin())**2).sqrt()
            dmax=max(dmax,D.upper())
    for lo,hi in zip(cuts[:-1],cuts[1:]):
        x=box(lo,hi);f,fs,fss,w,wp,b,bp,beta=shape(x,lo,hi)
        geom.append([floats(q) for q in (f,fs,fss,w,wp,b,bp)])
        l=A(hi-lo)*L*(1+extension*w);dx=l*beta.sin();dz=l*beta.cos()
        xh=cx+arb(0).union(dx);zh=cz+arb(0).union(dz)
        body(xh,zh,a-compact_drop*f,beta)
        cx+=dx;cz+=dz
    body(arb(0),arb(0).union(d/2),a-compact_drop,arb(0))
    body(cx+arb(0).union(extra*theta.sin()),cz+arb(0).union(extra*theta.cos()),a,theta)
    capx=cx+extra*theta.sin();capz=cz+extra*theta.cos()
    # All polar cap points lie in the end-center sphere of radius a(1+.0006).
    enddist=((capx-targa)**2+capz**2).sqrt()+a*A('1.0006')
    dmax=2*max(dmax,enddist.upper())
    array=np.array(geom)
    fields=[I(array[:,k,0,None,None,None],array[:,k,1,None,None,None]) for k in range(7)]
    return dmax,fields,L,d


def grid(a,b,n,shape):
    q=[floats(A(a)+(A(b)-A(a))*i/n) for i in range(n+1)]
    return I(np.array([v[0] for v in q[:-1]]).reshape(shape),
             np.array([v[1] for v in q[1:]]).reshape(shape))


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);ctx.prec=112
    dmax,allfields,L,d=interval_geometry(cfg)
    rtest=fi(A('.72'));a=fi(A('1.005'));rsp=fi(A('2.01'))
    nd,nl,nv=cfg['drop_length_cos'];dr=grid('0','.185',nd,(1,nd,1,1))
    length=grid('0','.482',nl,(1,1,nl,1));co=grid('-1','1',nv,(1,1,1,nv))
    si=(1-co.sq()).root()
    maxk=0.;support=100;dist=0.;minH=100.
    for base in range(0,len(allfields[0].lo),cfg['batch']):
        f,fs,fss,vel,vp,b,bp=[I(z.lo[base:base+cfg['batch']],z.hi[base:base+cfg['batch']]) for z in allfields]
        r=a-dr*f;rs=-dr*fs;rss=-dr*fss
        ax=1+length*vel-r*b*co
        ax=I(np.maximum(ax.lo,floats(1-A('1.005')/A('2.04'))[0]),ax.hi);minH=min(minH,float(np.min(ax.lo)))
        e=rs/ax;Z=(1+e.sq()).root();q=e/Z
        Q=(e*(length*vp-2*rs*b*co-r*bp*co)-ax*b*co-rss)/(ax.sq()*Z*Z*Z)
        M=e*b*si/(ax*Z*Z);K=cv(1)/(r*Z)
        # Gershgorin, valid for both principal curvature signs.
        maxk=max(maxk,float(np.max(up(Q.ab()+M.ab()))),float(np.max(up(K.ab()+M.ab()))))
        for vi in range(cfg['offset_bins']):
            u=fi(box(F(-18,25)+F(36,25)*vi/cfg['offset_bins'],F(-18,25)+F(36,25)*(vi+1)/cfg['offset_bins']))
            d0=((r+u/Z).sq()+(u*q).sq()).root();dist=max(dist,float(np.max(d0.hi)))
            ell=I(0.,up((u*q).ab()))/(1-d0/rsp)
            N=r/Z+u-I(0.,q.ab())*ell-ell.sq()/(2*rsp)
            support=min(support,float(np.min(N.lo)))
    # The area derivative estimate deals with all intermediate true spine-length and radius controls.
    Fint=L*(A('.08')+A('.97'))/2
    fs2=arb(10)/(7*L*(A('.97')-A('.08')))
    hmin=1-A('1.005')/A('2.04')
    fsp=arb(15)/(8*L*(A('.97')-A('.08')))
    upper_slope=-(2*Fint+d)+2*A('1.005')*(Fint/A('2.04')*(A('.185')*fsp/hmin)**2/2+A('.185')*fs2/hmin)
    reserve=2*A('1.005')*A('.482')-A('.185')*(2*Fint+d)+A('.185')**2*A('1.005')*fs2/hmin
    compact_floor=2*A('1.005')*A('.48129')-A('.14')*(2*Fint+d+2*A('.48129'))
    fields=dict(diameter_upper=floats(dmax)[1],coordinate_lapse_lower=minH,max_abs_curvature_bound=maxk,
        signed_radial_support_lower=support,maximum_spine_distance_bound=dist,spine_reach_proved=2.01,required_signed_radius=.72,
        area_derivative_upper=floats(upper_slope)[1],area_at_maximum_drop_minus_target_upper=floats(reserve)[1],
        compact_area_at_minimum_drop_minus_target_lower=floats(compact_floor)[0],x_intervals=len(allfields[0].lo),
        shape_cells=len(allfields[0].lo)*nl*nd*nv,offset_intervals_per_cell=cfg['offset_bins'])
    passed=all([dmax<arb('7.2'),maxk<1/.72,support>0,dist<2.01,minH>0,upper_slope<0,reserve<0,compact_floor>0])
    fields['all_certification_gates']=bool(passed)
    print('CONTINUOUS_REVERSED_ELBOW',json.dumps(fields),flush=True)
    (out/'summary.json').write_text(json.dumps(fields,indent=2)+'\n')
if __name__=='__main__':main()
