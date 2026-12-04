"""Outward interval test for the global direction chart of the transported mobile waist."""
import argparse
import hashlib
import json
import math
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

import mpmath as mp
import numpy as np

BASE='2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d'
WARM='2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b'


def down(x): return np.nextafter(x,-np.inf)
def up(x): return np.nextafter(x,np.inf)


class I:
    def __init__(self,lo,hi=None):
        self.lo=np.asarray(lo,dtype=float)
        self.hi=self.lo if hi is None else np.asarray(hi,dtype=float)

    def __getitem__(self,x):return I(self.lo[x],self.hi[x])

    def __add__(self,o):
        if not isinstance(o,I):o=I(o)
        return I(down(self.lo+o.lo),up(self.hi+o.hi))
    __radd__=__add__

    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,o):return self+(-o)
    def __rsub__(self,o):return o+(-self)

    def __mul__(self,o):
        if not isinstance(o,I):o=I(o)
        vals=np.array([self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi])
        return I(down(vals.min(axis=0)),up(vals.max(axis=0)))
    __rmul__=__mul__

    def inv(self):
        if np.min(self.lo)<=0:raise ArithmeticError('division by nonpositive interval')
        return I(down(1./self.hi),up(1./self.lo))

    def square(self):
        a,b=self.lo*self.lo,self.hi*self.hi
        lo=np.where((self.lo<=0)&(self.hi>=0),0.,np.minimum(a,b))
        return I(down(lo),up(np.maximum(a,b)))

    def sqrt(self):
        if np.min(self.lo)<0:raise ArithmeticError('negative squared norm')
        return I(down(np.sqrt(self.lo)),up(np.sqrt(self.hi)))

    def sum(self,axis):
        # Standard gamma_n bound for sums of signed IEEE binary64 terms.
        # n is below 64, and all coefficient and trigonometric scales are finite.
        n=self.lo.shape[axis]
        mag=np.maximum(abs(self.lo),abs(self.hi)).sum(axis=axis)
        err=(2*n*np.finfo(float).eps)*(mag+1.e-250)
        return I(down(self.lo.sum(axis=axis)-err),up(self.hi.sum(axis=axis)+err))


def rounded(x):
    a=np.asarray(x,dtype=float)
    return I(down(a),up(a))


class Spline:
    """Two rational de Boor splines for exact Bernstein endpoint conversion."""
    def __init__(self,knots,c):
        k=list(map(Q,knots))
        C=np.asarray(c,dtype=object)
        D=np.asarray([3*(C[i+1]-C[i])/(k[i+4]-k[i+1]) for i in range(len(C)-1)])
        self.tables=((k,C,3),(k[1:-1],D,2))

    @lru_cache(maxsize=512)
    def val(self,t,der):
        k,c,p=self.tables[der]
        span=min(len(c)-1,next((i-1 for i,x in enumerate(k) if x>t),len(c)-1))
        B=[Q(1)]
        for d in range(1,p+1):
            new=[];carry=Q(0)
            for j in range(d):
                s=span+j-d+1
                w=B[j]/(k[s+d]-k[s])
                new.append(carry+(k[s+d]-t)*w)
                carry=(t-k[s])*w
            B=new+[carry]
        return sum(x*y for x,y in zip(c[span-p:span+1],B))

    def tile(self,a,b):
        v,w=self.val(a,0),self.val(b,0);dt=b-a
        vals=[v,v+dt*self.val(a,1)/3,w-dt*self.val(b,1)/3,w]
        ds=[3*(y-x)/dt for x,y in zip(vals,vals[1:])]
        def hull(cs):return I(down(np.asarray(cs,float).min(axis=0)),up(np.asarray(cs,float).max(axis=0)))
        return hull(vals),hull(ds)


def seams(s,raw):
    rho,p,L=map(Q,[s['flat_radius'],s['pole_x'],s['meridian_scale']])
    X,T=raw.val(Q(1),0),raw.val(Q(1),1)
    goal=np.full_like(X,Q(0));goal[0,0]=p;goal[1,1]=-rho;goal[2,1]=rho
    tangent=np.full_like(X,Q(0));tangent[1,1]=L;tangent[2,1]=-L
    k,B,_=raw.tables[1]
    C=raw.tables[0][1]
    parity=(any(np.any(C[:,c,j]) for c in range(3) for j in range(C.shape[2]) if j%2!=(c!=0)))
    if (np.any(X!=goal) or np.any(T!=tangent) or np.any(B[-1]!=B[-2])
        or np.any(raw.val(Q(0),0)[0]) or np.any(raw.val(Q(0),1)[1:]) or np.any(B[0,0]!=B[1,0]) or parity):
        raise ArithmeticError('the exact waist reflection or cap-rim two-jet failed')


def inputs(source,warm):
    def read(p,h):
        d=p.read_bytes()
        if hashlib.sha256(d).hexdigest()!=h:raise ValueError('unexpected archived file digest')
        return json.loads(d)
    s,w=read(source,BASE),read(warm,WARM)
    j,k=s['radial_intervals'],s['angular_order']
    knots=[Q(0)]*4+[Q(i,j) for i in range(1,j)]+[Q(1)]*4
    c=np.full((j+3,3,k+1),Q(0),dtype=object)
    for row in s['rows']:c[:,row['component'],row['frequency']]=list(map(Q,row['coefficients']))
    raw=Spline(knots,c)
    seams(s,raw)
    internal=list(map(Q,w['meridian_internal_knots']))
    knots2=[Q(0)]*4+internal+[Q(1)]*4
    m=w['modes'];n=len(knots2)-4
    c=np.full((n,m+1),Q(0),dtype=object)
    z=np.array(list(map(Q,w['coefficients'])),dtype=object);k0=(n-5)*(m+1)
    c[2:-3]=z[:k0].reshape(n-5,m+1)
    c[:2,:m-1]+=z[k0:];c[:2,2:]-=z[k0:];c[:,0]+=1
    G=Spline(knots2,c)
    def cosq(k):return [1,0,-1,0][k%4]
    def sinq(k):return [0,1,0,-1][k%4]
    d=raw.val(Q(0),0);e=G.val(Q(0),0)
    a=abs(sum(d[2])*sum(e))
    b=abs(sum(v*sinq(i) for i,v in enumerate(d[1]))*sum(v*cosq(2*i) for i,v in enumerate(e)))
    zmin=min(row[0]-sum(abs(x) for x in row[1:]) for row in c)
    # Prove the entire physical graft for every axis in these rational boxes.
    # A recorded run's actual binary64 axes can be checked independently.
    boxes=((Q('1.11260911'),Q('1.11260915')),(Q('.59420440'),Q('.59420445')))
    if not all(l<v<h for (l,h),v in zip(boxes,(a,b))):raise ArithmeticError('algebraic waist axes')
    axes=tuple(I(down(float(l)),up(float(h))) for l,h in boxes)
    return s,raw,G,sorted(set(knots+knots2+[Q(.55)])),axes,down(float(zmin))


def angles(K,N):
    # The interval trigonometric library forms outward enclosures including pi.
    mp.iv.dps=28
    half=mp.iv.pi/2
    tables=[]
    for fn in [mp.iv.cos,mp.iv.sin]:
        pair=np.zeros((2,K+1,N))
        for i in range(K+1):
            for j in range(N):
                x=i*half*mp.iv.mpf([j,j+1])/N
                y=fn(x)
                pair[0,i,j]=down(float(y.a));pair[1,i,j]=up(float(y.b))
        tables.append(I(*pair))
    return tables


def spectral(C,D,A):
    co,si=A
    n=C.lo.shape[-1];k=np.arange(n)[:,None]
    basis=[co[:n],si[:n],co[:n]];diff=[-si[:n]*k,co[:n]*k,-si[:n]*k]
    def ev(coeffs,trigs):return [(coeffs[i,:,None]*a).sum(0) for i,a in enumerate(trigs)]
    return ev(C,basis),ev(D,basis),ev(C,diff)


def world(raw,G,a,b,A,rolled):
    C,D=raw.tile(a,b);X,S,V=spectral(C,D,A)
    if rolled:
        # All t in the physical lifting region. The flat-radius continuation
        # is <=rho+rho/8+stop<.176, and |theta|<.085 for these archived data.
        # |Jx|<=.176*.085, |Jz|<=.176*.085^2/2, |h_s|<=1.875/(.75*.38).
        # Derivatives of the clipped continuation R_s and taper h have |R_s|,|h|<=1.
        # The lift defined by the code uses positive Gauss weights summing to 2.
        # The same bounds hold for the exact transition arclength integral.
        def sym(x):return I(-x,x)
        for i,dx,dt,du in [(0,.015,.187+.154,.015),(2,.00064,.0077+.0066,.00064)]:
            X[i]=X[i]+sym(dx);S[i]=S[i]+sym(dt);V[i]=V[i]+sym(du)
    if G is None:return X,S,V
    c,d=G.tile(a,b);m=len(c.lo)
    co,si=A;k=(2*np.arange(m))[:,None]
    f=(c[:,None]*co[:2*m:2]).sum(0)
    ft=(d[:,None]*co[:2*m:2]).sum(0)
    fu=(c[:,None]*(-si[:2*m:2]*k)).sum(0)
    return [f*q for q in X],[f*q+ft*x for q,x in zip(S,X)],[f*q+fu*x for q,x in zip(V,X)]


def triple(X,V,S):
    return sum(X[i]*(V[(i+1)%3]*S[(i+2)%3]-V[(i+2)%3]*S[(i+1)%3]) for i in range(3))


def inner(X,S,V):
    x,y,z=X;xt,yt,zt=S;xu,yu,zu=V
    D=y.square()+z.square();r=D.sqrt()
    U=y*zu-z*yu;T=y*zt-z*yt;J=xt*U-xu*T
    M=(y*yt+z*zt)*U-(y*yu+z*zu)*T
    # q is the original physical x. The true advance satisfies
    # 0 <= x q'-q <= d + k*(start + width/2) < .113.
    # For delta >= -.02 and 0<=chi-x chi'<=3.06, the last debit .062 suffices.
    rows=[U,J,D]
    for l in [I(0.),rounded(Q(113,1000))]:
        rows.append(D*J-(x+l)*M-rounded(Q(62,1000))*r*J)
    return [float(v.lo.min()) for v in rows]


def run(source,warm,N,split,observed=None):
    s,raw,G,edges,axes,scale=inputs(source,warm)
    if (s['cylindrical_cap']!={'eta':.017,'ramp':.02975,'curvature':.58,'width':.38,'radial_stop':.08}
        or float(Q(s['pole_x']))<1.047 or abs(float(Q(s['flat_radius']))-.085)>1e-12 or abs(float(Q(s['meridian_scale']))-1.795)>.001):
        raise ValueError('rolled bounds are specific to the archived cap')
    boxes=(('1.11260911','1.11260915'),('.59420440','.59420445'))
    if observed is not None and not all(Q(l)<=Q(float(v))<=Q(h) for (l,h),v in zip(boxes,observed)):
        raise ValueError('actual serialized mobile axes fall outside the certified family')
    A=angles(s['angular_order'],N)
    C=rounded(raw.val(Q(0),0));d=rounded(G.val(Q(0),0));co,si=A
    old=spectral(C,C,A)[0]
    f=(d[:,None]*co[:2*len(d.lo):2]).sum(0)
    y,z=old[1]*f,old[2]*f
    # These half-quarter-plane signs certify degree one for the strictly
    # increasing old physical azimuth, including its two exact cardinal axes.
    if N%2 or min(z[:N//2].lo.min(),(-y[N//2:]).lo.min())<=0:
        raise ArithmeticError('the old waist winding was not certified')
    E=y.square()*axes[1].square().inv()+z.square()*axes[0].square().inv()
    r=(y.square()+z.square()).sqrt()
    delta=r*(E.sqrt().inv()-1)
    if delta.lo.min()<=-.02:raise ArithmeticError(('waist delta',delta.lo.min()))
    outer=Q(.55)
    # The lift is absent up through .788; a box touching its support can
    # use the uniform bound on the entire width, including its zero piece.
    lift_start=Q(78,100)
    def face_bounds(t):
        c=rounded(raw.val(t,0));d=rounded(G.val(t,0))
        x=spectral(c,c,A)[0][0]*(d[:,None]*co[:2*len(d.lo):2]).sum(0)
        return float(x.lo.min()),float(x.hi.max())
    core=face_bounds(Q(.025));face=face_bounds(outer)[0]
    if not (core[0]>.064 and core[1]<.068):raise ArithmeticError(('core face',core))
    lo=np.full(5,np.inf);tail=np.inf;count=0
    for a,b in zip(edges[:-1],edges[1:]):
        for i in range(split):
            l=a+(b-a)*i/split;r=a+(b-a)*(i+1)/split
            if r<=outer:
                X,S,V=world(raw,G,l,r,A,False)
                ls=inner(X,S,V)
                lo=np.minimum(lo,ls)
                if min(ls)<=0:raise ArithmeticError(('inner',float(l),float(r),ls))
            else:
                X,S,V=world(raw,None,l,r,A,r>=lift_start)
                q=float(triple(X,V,S).lo.min());tail=min(tail,q)
                if q<=0:raise ArithmeticError(('tail',float(l),float(r),q))
            count+=1
    if not np.all(np.isfinite(np.r_[lo,tail,scale,face])):raise ArithmeticError('nonfinite interval result')
    if not (face>.8 and scale>0):raise ArithmeticError(('face or old scale',face,scale))
    return dict(angular_cells=N,radial_cells=count,axis_boxes=boxes,recorded_binary64_axes=observed,waist_delta_lower=float(delta.lo.min()),
                inner_U_J_D_P0_P113_lower=lo.tolist(),outer_oriented_volume_lower=tail,
                incoming_face_x_lower=face,core_face_x_bounds=core,common_physical_core_halfwidth_lower=.0512,
                archived_multiplier_lower=scale,rolled_cap_support_lower=1.043)


def mobile_multiplier(path):
    d=json.loads(path.read_text());m=d['shape_modes'];n=d['mobile_modes']
    z=list(map(Q,d['shape']));beta=sum(abs(v) for v in z[-n:])
    if not (n>=1 and len(z)>n and (len(z)-n)%(m+1)==0):raise ValueError('bad saved design dimensions')
    z=z[:-n]
    lo=1-beta+min([Q(0)]+[z[i]-sum(abs(v) for v in z[i+1:i+m+1]) for i in range(0,len(z),m+1)])
    if lo<=0 or beta>Q(1,5):raise ArithmeticError('mobile radial multiplier budget')
    return dict(world_multiplier_lower=down(float(lo)),waist_l1_upper=up(float(beta)))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('warm',type=Path)
    p.add_argument('--angles',type=int,default=384);p.add_argument('--split',type=int,default=12)
    p.add_argument('--state',type=Path)
    p.add_argument('--axes',nargs=2,help='actual ellipse_axes from a saved mobile run, checked as binary64')
    a=p.parse_args();result=run(a.source,a.warm,a.angles,a.split,a.axes)
    if a.state:result['mobile']=mobile_multiplier(a.state)
    print(json.dumps(result,sort_keys=True))
