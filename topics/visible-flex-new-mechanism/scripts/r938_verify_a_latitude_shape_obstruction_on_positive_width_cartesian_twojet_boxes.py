"""Exact fixed-point interval witness for a finite collection of latitude two-jets.

A certificate concerns every exact curve passing through the supplied boxes.
Input fields themselves may be unverified numerical observations. Floating
point is used only to propose pairs; every accepted exclusion uses integers.
"""
from fractions import Fraction
from math import isqrt

import numpy as np

import r938_exclude_signed_conormal_pairs_on_a_fixed_material_latitude_using_only_two_jets as normal

B=1<<112


def ceilq(x,y):
    return -((-x)//y)


class I:
    __slots__=('lo','hi')
    def __init__(self,lo,hi):
        if lo>hi:raise ValueError('Empty numerical interval')
        self.lo,self.hi=int(lo),int(hi)
    @classmethod
    def rational(cls,x):
        f=Fraction(x);n,d=f.numerator*B,f.denominator
        return cls(n//d,ceilq(n,d))
    def __add__(self,b):
        return I(self.lo+b.lo,self.hi+b.hi)
    def __neg__(self):
        return I(-self.hi,-self.lo)
    def __sub__(self,b):
        return self+-b
    def __mul__(self,b):
        z=(self.lo*b.lo,self.lo*b.hi,self.hi*b.lo,self.hi*b.hi)
        return I(min(z)//B,ceilq(max(z),B))
    def sq(self):
        h=max(abs(self.lo),abs(self.hi))**2
        l=0 if self.lo<=0<=self.hi else min(abs(self.lo),abs(self.hi))**2
        return I(l//B,ceilq(h,B))
    def reciprocal(self):
        if self.lo<=0<=self.hi:raise ValueError('Noninvertible interval')
        return I(B*B//self.hi,ceilq(B*B,self.lo))
    def root(self):
        if self.hi<0:raise ValueError('Square root on negative interval')
        h=isqrt(self.hi*B)
        return I(isqrt(max(0,self.lo)*B),h+(h*h<self.hi*B))
    def absolute(self):
        return I(0 if self.lo<=0<=self.hi else min(abs(self.lo),abs(self.hi)),max(abs(self.lo),abs(self.hi)))


def add(a,b):return [x+y for x,y in zip(a,b,strict=True)]
def sub(a,b):return [x-y for x,y in zip(a,b,strict=True)]
def scale(a,t):return [x*t for x in a]
def dot(a,b):return sum((x*y for x,y in zip(a,b,strict=True)),I(0,0))
def square(a):return sum((x.sq() for x in a),I(0,0))
def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]


def vec(v,rad):
    return [I.rational(Fraction.from_float(float(x)))+I(-rad.hi,rad.hi) for x in v]


def frames(X,U,UU,errors):
    dx,du,duu=map(I.rational,errors)
    data=[]
    for a,b,c in zip(X,U,UU,strict=True):
        x=vec(a,dx);vel=vec(b,du);acc=vec(c,duu)
        speed=square(vel).root()
        if speed.lo<=0:return None
        e=scale(vel,speed.reciprocal())
        # Project using e x (A x e), avoiding loss by subtraction parallel to A.
        C=scale(cross(e,cross(acc,e)),speed.sq().reciprocal());k=square(C).root()
        if k.lo<=0:
            data.append((x,k,None,None));continue
        F=scale(C,k.reciprocal());data.append((x,k,F,cross(e,F)))
    return data


def choices(row,c):
    x,k,F,binormal=row
    if F is None:return None
    sn=c*k.reciprocal()
    lo=max(0,sn.lo);hi=min(B,sn.hi)
    if lo>hi:return []
    sn=I(lo,hi);one=I(B,B);cos=((one-sn)*(one+sn)).root()
    b=scale(binormal,sn);a=scale(F,cos)
    return [sub(b,a),add(b,a)]


def pairmargin(row1,ns1,row2,ns2,r):
    d=sub(row2[0],row1[0]);dd=square(d);r2=r.sq();rr=r+r
    return [[(r2*square(sub(n1,n2))+rr*dot(d,add(n1,n2)).absolute()-dd).lo
             for n2 in ns2] for n1 in ns1]


def suggested(X,k,F,Bi,i,j,r,c,count):
    # Sorting floating scores can only omit a witness, never prove a clause.
    mid=max(0.,.5*(c.lo+c.hi)/B);a=np.minimum(1.,mid/np.maximum(k,1e-250))
    term=a[:,None]*Bi;orth=np.sqrt(np.maximum(0.,1-a*a))[:,None]*F
    normals=[term-orth,term+orth];d=X[j]-X[i];ds=normal.dot(d,d)
    lower=np.full(len(i),np.inf)
    for x in normals:
        for y in normals:
            n=x[i];m=y[j]
            score=r*r*normal.dot(n-m,n-m)+2*r*abs(normal.dot(d,n+m))-ds
            lower=np.minimum(lower,score)
    return np.argsort(-lower)[:count]


def verify(X,U,UU,rational_radius,error_radii,shifts,parts,pair_budget):
    if type(parts) is not int or parts<1 or type(pair_budget) is not int or pair_budget<1:
        raise ValueError('Positive integer cell and witness budgets are required')
    r=I.rational(rational_radius)
    if r.lo<=0:raise ValueError('Need a positive exact radius')
    if len(error_radii)!=3 or any(Fraction(x)<0 for x in error_radii):raise ValueError('Invalid Cartesian error vector')
    data=frames(X,U,UU,error_radii)
    base=dict(radius=str(rational_radius),cartesian_component_errors=list(map(str,error_radii)),
              fixed_point_bits=112,arithmetic='integers with outward dyadic rounding',cells=[])
    if data is None:return dict(**base,status='angular velocity box contains a zero')
    max_lower=max(z[1].lo for z in data);min_upper=min(z[1].hi for z in data)
    lower=(I(max_lower,max_lower).sq()-r.reciprocal().sq())
    lo=0 if lower.hi<=0 else lower.root().lo
    hi=min_upper
    if lo>hi:
        return dict(**base,status='exact curvature-spread contradiction',c_lower_dyadic=str(lo),c_upper_dyadic=str(hi))
    X,k,F,Bi=normal.curve_samples(X,U,UU);i,j=normal.material_pairs(len(X),shifts)
    keep=np.array([data[a][2] is not None and data[b][2] is not None for a,b in zip(i,j,strict=True)],dtype=bool)
    i,j=i[keep],j[keep]
    if not len(i):return dict(**base,status='no bounded Frenet frame pair')
    endpoints=[lo+((hi-lo)*z)//parts for z in range(parts+1)]
    fi=(r.lo+r.hi)/(2*B)
    for ca,cb in zip(endpoints[:-1],endpoints[1:],strict=True):
        c=I(ca,cb);ids=suggested(X,k,F,Bi,i,j,fi,c,pair_budget);cache={};edges=[]
        for z in ids:
            a,b=int(i[z]),int(j[z])
            for h in (a,b):
                if h not in cache:cache[h]=choices(data[h],c)
            if len(cache[a])==0 or len(cache[b])==0:
                dead=a if not cache[a] else b
                base['cells'].append(dict(left=str(ca),right=str(cb),status='exhausted angular curvature',site=dead));break
            bounds=pairmargin(data[a],cache[a],data[b],cache[b],r)
            if min(map(min,bounds))>0:
                base['cells'].append(dict(left=str(ca),right=str(cb),status='single physical chord',
                        pair=[a,b],four_integer_lower_bounds=[[str(t) for t in rr] for rr in bounds]));break
            if max(map(max,bounds))>0:edges.append((a,b,bounds))
        else:
            if edges:
                starts=np.array([p for p,q,s in edges]);ends=np.array([q for p,q,s in edges])
                fail=np.array([[[s[a][b]>0 for p,q,s in edges] for b in range(2)] for a in range(2)])
                # Directed graph reachability here is discrete. Keep all forbidden
                # signs and their positive integer lower bounds for independent audit.
                clash=normal.implications(len(X),starts,ends,fail)
            else:clash=[]
            if len(clash):
                base['cells'].append(dict(left=str(ca),right=str(cb),status='inconsistent sign graph',
                      vertex=int(clash[0]),edges=[[p,q,[[str(t) for t in rr] for rr in s]] for p,q,s in edges]))
            else:
                base['cells'].append(dict(left=str(ca),right=str(cb),status='unresolved',tried_pairs=len(ids)))
    if len(base['cells'])!=parts or any(int(row['left'])!=a or int(row['right'])!=b
            for row,a,b in zip(base['cells'],endpoints[:-1],endpoints[1:],strict=True)):
        raise ValueError('Returned certificate did not account for every closed c-cell')
    omitted=sum(x['status']=='unresolved' for x in base['cells'])
    return dict(**base,status='exact conditional obstruction on the supplied boxes' if not omitted else 'unresolved',
                c_lower_dyadic=str(lo),c_upper_dyadic=str(hi),unresolved=omitted)
