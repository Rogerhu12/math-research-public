"""Polarize every R862 geometric row at two real material fields. No Jacobian is an operand."""
import numpy as np
from r860_marked_shell_and_world_constraints import TAU, RB, RIM, ZTOP, BOTTOM


class Pair:
    """Two real values and their supplied finite difference divided by the same parameter span."""
    __array_priority__=1000
    def __init__(self,left,right,slope):
        self.lo,self.hi,self.d=(np.asarray(x,dtype=np.longdouble) for x in (left,right,slope))

    @property
    def mid(self):
        return (self.lo+self.hi)/2

    def __getitem__(self,i):
        return Pair(self.lo[i],self.hi[i],self.d[i])

    def __neg__(self):
        return Pair(-self.lo,-self.hi,-self.d)

    def __add__(self,y):
        y=pair(y)
        return Pair(self.lo+y.lo,self.hi+y.hi,self.d+y.d)

    def __sub__(self,y):return self+-pair(y)
    def __rsub__(self,y):return pair(y)+(-self)
    __radd__=__add__

    def __mul__(self,y):
        y=pair(y)
        return Pair(self.lo*y.lo,self.hi*y.hi,self.d*y.mid+self.mid*y.d)

    __rmul__=__mul__

    def __truediv__(self,y):
        y=pair(y)
        if np.any(y.lo==0) or np.any(y.hi==0) or np.any(y.mid==0):
            raise ValueError('singular finite secant quotient')
        l,r=self.lo/y.lo,self.hi/y.hi
        return Pair(l,r,(self.d-(l+r)*y.d/2)/y.mid)

    def sum(self,axis=-1):
        return Pair(*(x.sum(axis=axis) for x in (self.lo,self.hi,self.d)))

    def reshape(self,*shape):
        return Pair(*(x.reshape(*shape) for x in (self.lo,self.hi,self.d)))


def pair(x):
    if isinstance(x,Pair):return x
    y=np.asarray(x,dtype=np.longdouble)
    return Pair(y,y,np.zeros_like(y))


def stack(xs,axis=-1):
    return Pair(*(np.stack([getattr(pair(x),k) for x in xs],axis=axis) for k in ('lo','hi','d')))


def dot(a,b):
    return (a*b).sum()


def cross(a,b):
    return Pair(np.cross(a.lo,b.lo),np.cross(a.hi,b.hi),np.cross(a.d,b.mid)+np.cross(a.mid,b.d))


def length(a):
    u=np.sqrt(np.sum(a.lo*a.lo,axis=-1));v=np.sqrt(np.sum(a.hi*a.hi,axis=-1))
    denom=u+v
    d=np.divide(np.sum((a.lo+a.hi)*a.d,axis=-1),denom,out=np.zeros_like(u),where=denom!=0)
    return Pair(u,v,d)


def plus(x):
    x=pair(x);l=np.maximum(x.lo,0);r=np.maximum(x.hi,0)
    both=(x.lo>0)&(x.hi>0)
    split=(x.lo>0)!=(x.hi>0)
    # The denominator is a sum of opposite-signed input magnitudes on this branch.
    alpha=np.divide(r-l,x.hi-x.lo,out=np.zeros_like(r),where=split)
    return Pair(l,r,np.where(both,x.d,np.where(split,alpha*x.d,0)))


def positive(x):
    a=plus(x);return a*a/(1+a)


def clip(a,low,high):
    a=pair(a)
    lo=np.clip(a.lo,low,high);hi=np.clip(a.hi,low,high)
    return Pair(lo,hi,plus(a-low).d-plus(a-high).d)


def rotate(a,phase):
    c=np.longdouble(np.cos(phase));s=np.longdouble(np.sin(phase))
    return stack((c*a[0]-s*a[1],s*a[0]+c*a[1],a[2]))


def material_rows(t,F,m,D,selected):
    a,b,aa,ab,bb=(F[i] for i in range(1,6))
    n=cross(a,b);area=length(n)
    if min(np.min(area.lo),np.min(area.hi))<=1e-12:raise ValueError('singular physical endpoint')
    n=n/area[...,None]
    m=m[:,None];D=D[:,None]
    h=[dot(a,a)/(m*m),dot(a,b)/(m*D),dot(b,b)/(D*D)]
    k=[dot(n,aa)/(m*m),dot(n,ab)/(m*D),dot(n,bb)/(D*D)]
    gram=stack((h[0]-1,np.sqrt(2.)*h[1],h[2]-1))
    delta=np.diff(t);wt=np.sqrt(np.r_[delta[0],delta[1:]+delta[:-1],delta[-1]]/(2*F.lo.shape[2]))[:,None,None]
    slabs=[gram*wt]
    for sign in (-1,1):
        e,f,g=[x+sign*TAU*y for x,y in zip(h,k,strict=True)]
        slabs.append(positive(-stack((e,g,e*g-f*f)))*wt)
    P=F[0].reshape(-1,3);N=n.reshape(-1,3)
    def point(mark):
        idx=mark['local']
        if idx is None:return pair(mark['P']),pair(mark['N'])
        return rotate(P[idx],mark['phase']),rotate(N[idx],mark['phase'])
    def rz(x):return stack((length(x[:2]),x[2]))
    mode,a,b=selected['diameter']
    x,_=point(a);y,_=point(b)
    if mode=='mixed_all_azimuth':x,y=rz(x),rz(y)*np.array([-1.,1.])
    diam=length(x-y);features=[.03*diam/TAU-1]
    w=selected['witness'];x,_=point(w['src'])
    for alpha,mk in zip(w['bary'],w['dest'],strict=True):
        y,_=point(mk);x=x-alpha*y
    features.append(.3-length(x)/diam)
    for q in selected['nodes']:
        x,n=point(q['src']);y,_=point(q['dest']);u=y-x;den=dot(u,u)
        if min(den.lo,den.hi)<1e-25:raise ValueError('coincident physical samples')
        features.append(2*TAU*q['sign']*dot(n,u)/den-1)
    for q in selected['revolved']:
        name=q['name'];x,n=point(q['src']);sign=q['sign']
        if name.startswith('active_'):x=x+sign*TAU*n
        u=rz(x);radius=TAU
        if 'circle' in q:
            rr,z,nr,nz=q['circle']
            if name.startswith('circle_to'):rr,z=abs(rr+sign*TAU*nr),z+sign*TAU*nz
            off=u-np.asarray([rr,z])
        elif name=='central_marked_disk_sufficient':
            off=u-stack((clip(u[0],0.,.25),clip(u[1],BOTTOM-.000025,BOTTOM)));radius=2*TAU
        else:
            top='top' in name;lo,hi=(RB,RIM) if top else (.25,selected['bottom_outer'])
            z=ZTOP if top else BOTTOM
            if not name.startswith('active_'):z+=sign*TAU*(1 if top else -1)
            off=stack((u[0]-clip(u[0],lo,hi),u[1]-z))
        features.append(1-dot(off,off)/(radius*radius))
    slabs.append(positive(stack(features)))
    return Pair(*(np.concatenate([getattr(y,k).reshape(-1) for y in slabs]) for k in ('lo','hi','d')))
