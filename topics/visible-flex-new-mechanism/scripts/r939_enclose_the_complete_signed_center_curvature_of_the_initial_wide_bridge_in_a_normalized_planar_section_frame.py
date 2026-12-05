"""Fixed-component Schur enclosure of the complete initial normalized center bridge.

In the reference planar frame (n,t), the physical horizontal section is M Y,
where Y is a convex sum of normalized support curves, and M is the two true
mirror widths. The component of Y_ZZ along t drops from the normal equation.
"""
import math
from fractions import Fraction as Q
from math import comb
import numpy as np
from flint import arb
import r939_enclose_the_actual_wide_native_biquintic_center_and_its_six_support_traces_on_every_source_cell_meeting_the_initial_bridge as donor
import r939_enclose_every_horizontal_support_trace_of_the_actual_uniform_rolling_spindle_using_its_full_meridian_and_monotone_normal_height as upper

ar=donor.ar;I=ar.I
iv=ar.iv;bits=upper.bits
def q(x):return Q(float(x))
def wrap(x):return ar.arbI(arb(str(x.numerator))/arb(str(x.denominator)))
def bound(x):
    x=float(x)
    return I(ar.DOWN(x),ar.UP(x))
def swap(x):return I(x.l.T,x.h.T)
def vec(x,y):return bits([x,y])
def parts(x):return x[...,0],x[...,1]
def add(u,v):return [u[i]+v[i] for i in range(2)]
def dot(u,v):return u[0]*v[0]+u[1]*v[1]
def dscale(v,m):return [v[j]*m[j] for j in range(2)]
def length(v):return (v[0].sq()+v[1].sq()).sqrt()
def lohi(x,y):return I(x.l,y.h)
def hull(a,b):return upper.hull(a,b)


class Angular:
    def __init__(self,n):
        self.n=n;self.sectors=donor.Sectors(n);self.dp=ar.arbI(arb.pi())/n
    def trig(self,index):
        # The endpoint values are Arb enclosures. A second-derivative interpolation
        # bound includes any interior extremum. Endpoint errors enter by convexity.
        out=[];extra=self.dp.sq()*.5
        for x in (self.sectors.co,self.sectors.si):
            out.append(ar.inflate(hull(x[index%self.n],x[(index+1)%self.n]),extra))
        return out


class Table:
    def __init__(self,edges,low,high):
        self.edges=edges;self.lo=low;self.hi=high
        self.n=low.shape[1];self.angles=Angular(self.n)
    def __call__(self,z,cp,sp):
        Z,A,B=np.broadcast_arrays(z.l,cp.l,sp.l)
        shape=Z.shape
        def cast(x):return I(np.broadcast_to(x.l,shape),np.broadcast_to(x.h,shape))
        z,cp,sp=map(cast,(z,cp,sp))
        if z.l.min()<self.edges[0] or z.h.max()>self.edges[-1]:
            raise ArithmeticError('A requested donor height lies outside its certified table')
        az,bz=self.angles.sectors.enclosure(bits([cp,sp]))
        L=np.maximum(0,np.searchsorted(self.edges,z.l,side='left')-1);H=np.minimum(len(self.edges)-2,np.searchsorted(self.edges,z.h,side='right')-1)
        lo=np.full(shape+(6,),np.inf);hi=np.full_like(lo,-np.inf)
        for j in range(int((H-L).max())+1):
            row=np.minimum(L+j,H)
            for k in range(int((bz-az).max())+1):
                col=np.minimum(az+k,bz)%self.n
                lo=np.minimum(lo,self.lo[row,col]);hi=np.maximum(hi,self.hi[row,col])
        return I(lo,hi)
    def tight_axis(self,z,axis):
        # The value at a fixed chart edge is enclosed by *both* closed boxes.
        col=axis*(self.n//4);L=np.maximum(0,np.searchsorted(self.edges,z.l,side='left')-1)
        U=np.minimum(len(self.edges)-2,np.searchsorted(self.edges,z.h,side='right')-1)
        low=np.full(z.l.shape+(6,),np.inf);high=np.full_like(low,-np.inf)
        for j in range(int((U-L).max())+1):
            row=np.minimum(L+j,U)
            lo=np.maximum(self.lo[row,col,:],self.lo[row,(col-1)%self.n,:])
            hi=np.minimum(self.hi[row,col,:],self.hi[row,(col-1)%self.n,:])
            low=np.minimum(low,lo);high=np.maximum(high,hi)
        if np.any(low>high):raise ArithmeticError('Neighboring closed donor cells disagree')
        return I(low,high)


def step(x,width):
    """Stopped physical offset and its first two derivatives on a closed box."""
    s=upper.clip(x/width,0.,1.)
    def fn(v):return v-v*v*v*v*(2.5+v*(-3+v))
    def d(v):return I(1)-v*v*v*(10+v*(-15+6*v))
    value=lohi(fn(I(s.l)),fn(I(s.h)))*width
    v=lohi(d(I(s.h)),d(I(s.l)));vv=-30*s.sq()*(I(1)-s).sq()/width
    stop=x.l>=width;zero=I(np.zeros_like(x.l))
    return upper.choose(stop,zero+I(width)*.5,value),upper.choose(stop,zero,v),upper.choose(stop,zero,vv)


def inverse_width(a,b,c):
    rec=I(1)/a
    return rec,-b*rec.sq(),2*b.sq()*rec.sq()*rec-c*rec.sq()


def normalized(profile,z,cp,sp,edge,sg,width):
    t,d,dd=step((z-edge)*sg,width);zz=edge+sg*t;dd=sg*dd
    axes=[]
    for axis in (0,1):
        A=profile.tight_axis(zz,axis);h,p,k=[A[...,i] for i in (0,1,2)]
        axes.append(inverse_width(h,p*d,k*d.sq()+p*dd))
    (a,da,ka),(b,db,kb)=axes
    v=[a*cp,b*sp];norm=length(v);n=[x/norm for x in v];t=[-n[1],n[0]]
    raw=profile(zz,*n);h,p,k,hw,hwz,r=[raw[...,j] for j in range(6)]
    zu=[da*cp,db*sp];uu=[-a*sp,b*cp];zzv=[ka*cp,kb*sp];zuv=[-da*sp,db*cp]
    sn=dot(n,zu);su=dot(n,uu);tw=dot(t,zu)/norm;tu=dot(t,uu)/norm
    def val(u):return dot(n,u)*h+dot(t,u)*hw
    return [norm*h,val(zu)+norm*p*d,val(zzv)+norm*r*tw.sq()+2*d*(sn*p+norm*hwz*tw)+norm*(k*d.sq()+p*dd),
            val(uu),val(zuv)+norm*r*tw*tu+d*(su*p+norm*hwz*tu),(a*b).sq()*r/(norm.sq()*norm)]


def rounded(cp,sp,j):
    if j==0:return [I(1.),I(0.),I(0.),I(0.),I(0.),I(1.)]
    a=.27 if j==1 else .29
    angles=np.array([0.,np.pi/2]) if j==1 else np.array([np.pi/4,3*np.pi/4])
    scale=float(sum(np.hypot(np.cos(t),a*np.sin(t)) for t in angles))
    h=iv(0);t=iv(0);rho=iv(0)
    for theta in angles:
        c=ar.arbI(arb(float(theta)).cos());s=ar.arbI(arb(float(theta)).sin())
        C=cp*c+sp*s;S=sp*c-cp*s;d=(C.sq()+I(a).sq()*S.sq()).sqrt()
        h=h+d;t=t+(I(a).sq()-1)*C*S/d;rho=rho+I(a).sq()/(d*d*d)
    return [h/scale,iv(0),iv(0),t/scale,iv(0),rho/scale]


def matrix_margin(width,weight,items,cp,sp,B):
    mx,my=width;v=[iv(0) for _ in range(6)]
    for j,F in enumerate(items):
        h,p,k,t,b,r=F;w,d,dd=weight[j]
        for i,term in enumerate([w*h,d*h+w*p,dd*h+2*d*p+w*k,w*t,d*t+w*b,w*r]):v[i]=v[i]+term
    h,p,k,t,b,r=v
    n0=[cp,sp];t0=[-sp,cp]
    sw=[mx[0],my[0]];d=[mx[1],my[1]];dd=[mx[2],my[2]]
    raw=[cp/sw[0],sp/sw[1]];nn=length(raw);n=[x/nn for x in raw]
    tt=dscale(t0,sw);kt=length(tt);tang=[x/kt for x in tt]
    Y=[h*cp-t*sp,h*sp+t*cp];Yz=[p*cp-b*sp,p*sp+b*cp]
    cz=add(dscale(Y,d),dscale(Yz,sw));pv=dot(n,cz);V=dot(tang,cz)
    a=(I(1)+pv.sq()).sqrt();c=I(1)/(nn*r*kt.sq());m=-dot(n,dscale(t0,d))/kt
    nzz=dot(n,add(dscale(Y,dd),[2*x for x in dscale(Yz,d)]))+k/nn
    A=a*B
    # These are the same scalar Schur complement, with two different
    # interval dependency patterns. Intersect both rigorous lower bounds.
    d1=-nzz+A*(a.sq()+V.sq())-(m+A*V).sq()/(c+A)
    d2=-nzz+A*a.sq()+(A*c*V.sq()-2*m*A*V-m.sq())/(c+A)
    return np.maximum(d1.l,d2.l),np.minimum(d1.h,d2.h),r.l


def casteljau(coeff,x):
    c=coeff
    while len(c)>1:c=[(1-x)*u+x*v for u,v in zip(c,c[1:])]
    return c[0]


def bspline(t,cc,x,k=5):
    if x==1:return cc[-1]
    i=max(j for j in range(len(cc)) if t[j]<=x)
    d=list(cc[i-k:i+1])
    for z in range(1,k+1):
        for a in range(k,z-1,-1):
            lo=t[i-k+a];hi=t[i+1+a-z];u=(x-lo)/(hi-lo)
            d[a]=(1-u)*d[a-1]+u*d[a]
    return d[k]


def inverse_matrix(mat):
    n=len(mat);s=[row+[Q(j==i) for j in range(n)] for i,row in enumerate(mat)]
    for i in range(n):
        k=next(k for k in range(i,n) if s[k][i]);s[i],s[k]=s[k],s[i]
        r=s[i][i];s[i]=[v/r for v in s[i]]
        for k in range(n):
            if k==i:continue
            r=s[k][i];s[k]=[a-r*b for a,b in zip(s[k],s[i])]
    return [row[n:] for row in s]


class Radial:
    def __init__(self,curve,weights,knots,stop):
        z=list(map(q,curve['z']));lo,hi=z[0],z[-1];L=hi-lo
        t=list(map(q,knots));pair=sorted(set(z+[lo+L*x for x in t]+[lo+q(stop),hi-q(stop)]))
        self.bounds=pair;self.polys=[]
        grid=[Q(j,5) for j in range(6)]
        inv=inverse_matrix([[comb(5,k)*v**k*(1-v)**(5-k) for k in range(6)] for v in grid])
        source_c=curve['c'];cc=[[q(x) for x in weights[:,j]] for j in range(5)]
        for a,b in zip(pair,pair[1:]):
            row=[];idx=next(j for j in range(len(z)-1) if z[j]<=a<z[j+1])
            for j in range(7):
                if j<2:
                    C=[q(x) for x in source_c[:,idx,j]]
                    v=[casteljau(C,(a+(b-a)*s-z[idx])/(z[idx+1]-z[idx])) for s in grid]
                else:v=[bspline(t,cc[j-2],(a+(b-a)*s-lo)/L) for s in grid]
                c=[sum(l*x for l,x in zip(r,v)) for r in inv];ders=[]
                for der in range(4):
                    if min(c)==max(c)==0:ders.append(I(np.zeros(len(c))))
                    else:
                        v=[bound(x) for x in c];ders.append(I(np.array([k.l for k in v]),np.array([k.h for k in v])))
                    c=[(len(c)-1)*(y-x)/(b-a) for x,y in zip(c,c[1:])]
                row.append(ders)
            self.polys.append(row)
    def box(self,cell,j,count):
        a,b=self.bounds[cell:cell+2]
        lo=wrap(a);w=wrap(b-a)
        t=I(j)/count;v=lohi(t,(I(j)+1)/count)
        z=lo+w*v
        center=(I(j)+.5)/count
        rad=I(.5)/count*w
        out=[]
        for curves in self.polys[cell]:
            vals=[]
            for k in range(3):
                c=curves[k];p=[c[i] for i in range(len(c.l))]
                value=casteljau(p,center)
                e=curves[k+1].absup().max()*rad
                v=ar.inflate(value,e)
                vals.append(I(np.maximum(v.l,c.l.min()),np.minimum(v.h,c.h.max())))
            out.append(vals)
        return z,out[:2],out[2:]
