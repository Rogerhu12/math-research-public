"""Finite Cartesian moves on a restored physical helical sphere.

The old groups retain their original composition. Each new group evaluates every
field on one incoming position and then adds the resulting vectors simultaneously.
The gain therefore parametrizes an affine line in every one of its six spatial
jets and in both transported short-chord rules.
"""
import numpy as np
from fractions import Fraction
from math import isqrt
from numpy.polynomial.chebyshev import chebvander, chebroots, chebval
from r938_joint_compact_transverse_two_jets_at_both_helical_contact_points import (
    ContactPatchPath, PatchEndpoint, Box, columns, physical_weight)


def delta(Y, moments, mesh, t, group):
    dY=np.zeros_like(Y)
    dm=[np.zeros_like(rule) for rule in moments]
    for s in group:
        w=physical_weight(t,s)
        if not w:continue
        B,Q=columns(Y,moments,mesh,s)
        co=w*np.asarray(s['coefficients'])
        n=np.asarray(s['axes'][2])
        dY+=(B@co)[:,:,None]*n
        for d,q in zip(dm,Q,strict=True):d+=(q@co)[:,:,None]*n
    return dY,dm


def lip_bound(group):
    # The bound uses the exact saved binary coefficients. For the unit support
    # of (1-|v|^2)^4 its gradient norm is at most 2.
    def upper_sqrt(x):
        n=(x.numerator<<80);d=x.denominator;k=isqrt(n//d)
        return Fraction(k+int(k*k*d<n),1<<40)
    total=Fraction(0)
    for s in group:
        E,F,n=[[Fraction(v) for v in row] for row in s['axes']]
        zk,x,y,a,b,c=map(Fraction,s['coefficients'])
        ee=sum(v*v for v in E);ff=sum(v*v for v in F);ef=sum(i*j for i,j in zip(E,F,strict=True))
        op=upper_sqrt(max(ee,ff)+abs(ef))*upper_sqrt(sum(v*v for v in n))
        first=upper_sqrt(x*x+y*y);second=max(abs(a)+abs(b),abs(b)+abs(c))
        total+=op*(2*abs(zk)+3*first+2*second)
    return total


class ParallelPath(ContactPatchPath):
    def __init__(self,*args):
        super().__init__(*args)
        self.parallel=[];self.proposed=[];self.cache_parallel={}

    def actual(self,e,h):
        key=e,h;entry=self.cache_parallel.get(key)
        if entry is None:t,phys,Y,ms=super().actual(e,h);j=0
        else:j,t,phys,Y,ms=entry
        for group in self.parallel[j:]:
            d,dm=delta(Y,ms,self.mesh,phys,group);Y=Y+d
            ms=[x+y for x,y in zip(ms,dm,strict=True)]
        self.cache_parallel[key]=(len(self.parallel),t,phys,Y,ms)
        if self.proposed:
            d,dm=delta(Y,ms,self.mesh,phys,self.proposed)
            Y=Y+d;ms=[x+y for x,y in zip(ms,dm,strict=True)]
        return t,phys,Y,ms


class ParallelEndpoint(PatchEndpoint):
    def __init__(self,*args):
        super().__init__(*args);self.parallel=[]

    def values(self,label,unused=None):
        initial,P=super().values(label)
        for group in self.parallel:
            inc=[Box(0.) for _ in range(3)]
            for s in group:
                w=physical_weight(1.,s)
                if not w:continue
                if w!=1.:raise ValueError('terminal bump must attain zero or one')
                E,F,n=s['axes'];r=Box(s['radius'])
                def coordinate(a):
                    return sum((x-c)*u for x,c,u in zip(P,s['center'],a,strict=True))/r
                u=coordinate(E);v=coordinate(F)
                g=(1.-u.sq()-v.sq()).clip(0.,1.);z=s['coefficients']
                p=z[0]+z[1]*u+z[2]*v+z[3]*u.sq()/2+z[4]*u*v+z[5]*v.sq()/2
                amp=r*g.sq().sq()*p
                inc=[i+amp*a for i,a in zip(inc,n,strict=True)]
            P=[x+i for x,i in zip(P,inc,strict=True)]
        return initial,P


def dot(a,b):return np.sum(a*b,axis=-1)


def matrices(Y,W,upper,lower,alpha):
    T=Y[:,:,1:3];H=Y[:,:,3:]
    A=W[None]@T
    a=dot(A[:,:,0],A[:,:,0]);b=dot(A[:,:,0],A[:,:,1]);c=dot(A[:,:,1],A[:,:,1])
    gram=[2*upper-a-c,(upper-a)*(upper-c)-b*b,a+c-2*lower,(a-lower)*(c-lower)-b*b]
    u=T[:,:,0];v=T[:,:,1];N=np.cross(u,v);K=dot(N,N)
    e=dot(u,u);f=dot(u,v);g=dot(v,v)
    l=dot(N,H[:,:,0]);m=dot(N,H[:,:,1]);n=dot(N,H[:,:,2])
    tr=g*l+e*n-2*f*m;det=l*n-m*m
    k=alpha**2*K*K;C=k+det
    return gram+[K,k-det,C,C*C-alpha**2*K*tr*tr]


def line_table(sh,e,h,group,row,x,limits,tau):
    _,t,Y,ms=sh.actual(e,h)
    V,Vs=delta(Y,ms,sh.mesh,t,group)
    ids={tuple(p):i for i,p in enumerate(sh.mesh.labels)}
    selected=sorted({ids[tuple(p)] for p in (row['gram_peak'][0],row['minimum'][0],
                        row['curvature'][1],*row['balls'][1:3])})
    # The same complete two-jet supplies the exact algebraic direction of both principal curvatures.
    Yline=Y[None,selected]+x[:,None,None,None]*V[None,selected]
    upper,lower,alpha,ball=limits
    mats=matrices(Yline,sh.mesh.W[selected],upper,lower,alpha)
    degrees=list(np.repeat([2,4,2,4,4,8,8,16],len(selected)))
    parts=[v.reshape(len(x),-1) for v in mats]
    i0,j0=[ids[tuple(p)] for p in row['balls'][1:3]]
    def line(a,b):return a[None]+x[:,None]*b
    for i,j in ((i0,j0),(j0,i0)):
        short=sh.mesh.short
        if (i,j) in short.same or (j,i) in short.same:continue
        N=np.cross(line(Y[i,1],V[i,1]),line(Y[i,2],V[i,2]))
        if (i,j) in short.index:
            ix,side=short.index[i,j]
            pairs=[(line(m[ix,0],d[ix,0]),line(m[ix,side],d[ix,side]))
                   for m,d in zip(ms,Vs,strict=True)]
        else:
            chord=line(Y[j,0]-Y[i,0],V[j,0]-V[i,0]);pairs=[(chord,chord)]
        for U,normal_moment in pairs:
            length=dot(U,U)
            gap=ball**2*dot(N,N)*length**2-(2*tau*dot(N,normal_moment))**2
            parts.extend((length[:,None],gap[:,None]));degrees.extend((2,8))
    return np.concatenate(parts,axis=1),degrees


def propose_gains(shells,train,observed,group,scales,family,tau,maxgain):
    # Real-root recovery and interval tests use binary arithmetic as proposals;
    # every actual scalar gain is tested again on the complete affected grids.
    degree=16
    u=np.cos((np.arange(degree+1)+.5)*np.pi/(degree+1))
    x=maxgain*(u+1.)/2
    caps=scales*np.array([1.000001,1.005,1.005,1.002])
    caps[family]=scales[family]*(1.-1.e-7)
    limits=(1+caps[0],max(1.-caps[0],1.-caps[3]),caps[1]/tau,caps[2])
    vals=[];degs=[]
    for net,e,h in sorted(train):
        v,ds=line_table(shells[net],e,h,group,observed[net,e,h],x,limits,tau)
        vals.append(v);degs.extend(ds)
    y=np.concatenate(vals,axis=1)
    if not np.all(np.isfinite(y)):return [],dict(reason='nonfinite finite-step coefficients')
    scale=np.max(abs(y),axis=0)
    y=y/np.maximum(scale,1.e-300)
    coeff=np.linalg.solve(chebvander(u,degree),y)
    roots=[-1.,1.];count=0
    for i,d in enumerate(degs):
        coeff[d+1:,i]=0.
        c=coeff[:d+1,i]
        # Positive Bernstein/interval proof is not claimed, just a cheap safe
        # triangle-bound skip for this numerical root proposal.
        if abs(c[0])>np.sum(abs(c[1:]))*(1.+1.e-11):continue
        cc=np.trim_zeros(c,'b')
        if len(cc)>1:
            try:rr=chebroots(cc)
            except np.linalg.LinAlgError:continue
            good=[float(v.real) for v in rr if abs(v.imag)<1.e-7 and -1<v.real<1]
            roots.extend(good);count+=len(good)
    edges=np.unique(np.round(roots,12))
    middle=(edges[:-1]+edges[1:])/2
    good=middle[np.min(chebvander(middle,degree)@coeff,axis=1)>=-1.e-9]
    bands=[];consecutive=False
    for a,b,m in zip(edges[:-1],edges[1:],middle,strict=True):
        if m not in good:consecutive=False;continue
        if consecutive:bands[-1][1]=b
        else:bands.append([a,b])
        consecutive=True
    new=[]
    for a,b in sorted(bands,key=lambda v:v[1],reverse=True):
        for w in (.94,.65,.32):
            gain=maxgain*(1.+a+w*(b-a))/2
            if gain>1.e-9:new.append(float(gain))
    return new[:8],dict(finite_rows=len(degs),interior_polynomial_roots=count,
                         connected_proposal_intervals=[[float(maxgain*(1.+a)/2),float(maxgain*(1.+b)/2)] for a,b in bands])
