"""Directed support of the complete two corrected torus endpoints in the forward material chart.

The input arrays are binary64 parameters. All spectral norms and interpolation errors below are upper bounds. The integer point-cloud diameter uses the full cloud, without a floating hull filter.
"""
from pathlib import Path
import json
import numpy as np


def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)


class I:
    def __init__(self,lo,hi=None):
        self.l=np.asarray(lo,float);self.h=self.l if hi is None else np.asarray(hi,float)
    def __add__(x,y):
        y=box(y);return I(down(x.l+y.l),up(x.h+y.h))
    __radd__=__add__
    def __neg__(x):return I(-x.h,-x.l)
    def __sub__(x,y):return x+(-box(y))
    def __rsub__(x,y):return box(y)+(-x)
    def __mul__(x,y):
        y=box(y);p=[x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h]
        return I(down(np.minimum.reduce(p)),up(np.maximum.reduce(p)))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=box(y)
        if np.any((y.l<=0)&(y.h>=0)):raise ArithmeticError('division by interval containing zero')
        return x*I(down(1/y.h),up(1/y.l))
    def __getitem__(x,idx):return I(x.l[idx],x.h[idx])
    def mag(x):return np.maximum(abs(x.l),abs(x.h))
    def sq(x):
        return I(np.maximum(0.,down(np.where((x.l<=0)&(x.h>=0),0.,np.minimum(x.l*x.l,x.h*x.h)))),
                 up(x.mag()*x.mag()))
    def expand(x,e):
        e=box(e).h;return I(down(x.l-e),up(x.h+e))
    def roll(x,shift,axis):return I(np.roll(x.l,shift,axis),np.roll(x.h,shift,axis))
    def union(x,y):
        y=box(y);return I(np.minimum(x.l,y.l),np.maximum(x.h,y.h))


def box(x):return x if isinstance(x,I) else I(x)
def stack(items,axis=-1):return I(np.stack([box(x).l for x in items],axis),np.stack([box(x).h for x in items],axis))
def isum(items):
    it=iter(items);z=box(next(it))
    for y in it:z=z+y
    return z
def normlast(x):
    x=box(x);s=isum(x[...,j].sq() for j in range(x.l.shape[-1]))
    return I(down(np.sqrt(np.maximum(s.l,0.))),up(np.sqrt(s.h)))
def radius(x):return float(np.max(normlast(x).h))
def dist0(x):return box(x).mag().max()
def matbound(M):
    row=max(float(isum(I(M.mag()[i,j]) for j in range(3)).h) for i in range(3))
    col=max(float(isum(I(M.mag()[i,j]) for i in range(3)).h) for j in range(3))
    return up(np.sqrt((I(row)*col).h))
def linear(X,M):
    return stack([isum(X[...,i]*M[i,j] for i in range(3)) for j in range(3)])
def tr(M):return I(M.l.T,M.h.T)
def differences(c,a):return (c-c.roll(1,a))*c.l.shape[a]


class Spline:
    def __init__(self,C,degree=(5,5)):
        self.C=box(C);self.shape=self.C.l.shape[:2];self.degree=degree
        self.first=[differences(self.C,i) for i in range(2)]
        self.second=[[differences(self.first[i],j) for j in range(2)] for i in range(2)]
        self.radius=radius(self.C)
        self.D=[radius(x) for x in self.first]
        self.H=[[radius(x) for x in row] for row in self.second]

    def knot(self,z,axis):
        n=self.shape[axis];degree=self.degree[axis]
        mid=.5*(z.l+z.h);a=mid*n
        j=np.floor(a).astype(np.int64);f=I(a)-I(j)
        # Evaluate at the mathematical coordinate a/n. The argument error
        # is paid through the full component derivative bound below.
        err=(z-I(a)/n).mag()
        weights=[I(np.ones_like(f.l))]
        for m in range(1,degree+1):
            current=[];carry=I(np.zeros_like(f.l))
            for k,b in enumerate(weights):
                tmp=b/m
                current.append(carry+(I(k+1)-f)*tmp)
                carry=(f+(m-1-k))*tmp
            weights=current+[carry]
        return (j[:,None]+3-degree+np.arange(degree+1))%n,weights,err

    def at(self,z):
        a,x,ex=self.knot(z[:,0],0);b,y,ey=self.knot(z[:,1],1)
        val=isum(isum(self.C[a[:,i],b[:,j]]*y[j][:,None] for j in range(len(y)))*x[i][:,None] for i in range(len(x)))
        return val.expand((I(ex)*self.D[0]+I(ey)*self.D[1])[:,None])


def exp_small(a):
    a=box(a)
    if a.mag()>.25:raise ArithmeticError('bounded exponential argument exceeded')
    val=I(1.);term=I(1.)
    for n in range(1,23):
        term=term*a/n;val=val+term
    return val.expand(I(2.)*I(term.mag())*I(a.mag())/23.)


def mob(X,b):
    ss=isum(X[:,j].sq() for j in range(3));bb=isum(b[j].sq() for j in range(3))
    den=I(1.)-2*isum(X[:,j]*b[j] for j in range(3))+ss*bb
    if den.l.min()<=0:raise ArithmeticError('special conformal map denominator could vanish')
    return (X-ss[:,None]*b)/den[:,None]


def mob_bounds(R,d,h,b):
    v=I(radius(b));lower=I(1.)-v*R
    if lower.l<=0:raise ArithmeticError('coarse global pole separation is insufficient')
    Rnew=I(R)/lower
    hnew=[I(h[i])/lower.sq()+2*v*I(d[i]).sq()/(lower.sq()*lower) for i in range(2)]
    return float(Rnew.h),[float((I(k)/lower.sq()).h) for k in d],[float(k.h) for k in hnew]


class Map:
    def __init__(self,r):
        self.core=Spline(r['c']);self.disp=Spline(r['chart']);self.shift=I(r['shift'])
        amt=I(r['normal_weights'])[:,None]*I(r['unmultiplied_normal'])
        shape=r['normal_field'].shape
        self.normal=Spline(I(amt.l.reshape(shape),amt.h.reshape(shape)).union(r['normal_field']))
        self.outer=Spline(r['outer']);self.L=I(r['linear']);self.b=I(r['b']);self.ret=I(r['ret_b'])
        co=r['return_coeff'];D=r['ret_basis']
        self.M=(I(np.eye(3))+isum(I(co[j])*I(D[j]) for j in range(5))).union(r['post_linear'])
        self.scale=exp_small(co[5])
        q=self.disp
        self.qfirst=np.array([[up(np.max(q.first[a].mag()[...,j])+int(a==j)) for j in range(2)] for a in range(2)])
        self.qsecond=np.array([[np.max(q.second[a][a].mag()[...,j]) for j in range(2)] for a in range(2)])
        d=self.core.D;h=[self.core.H[i][i] for i in range(2)]
        R,d,h=mob_bounds(self.core.radius,d,h,self.b)
        s=I(matbound(self.L))
        R=float(((I(R)+self.normal.radius)*s+self.outer.radius).h)
        nd=[];nh=[]
        for a in range(2):
            dd=(I(d[a])+self.normal.D[a])*s+isum(I(self.qfirst[a,j])*self.outer.D[j] for j in range(2))
            hq=isum(I(self.qfirst[a,i])*self.qfirst[a,j]*self.outer.H[i][j] for i in range(2) for j in range(2))
            hh=(I(h[a])+self.normal.H[a][a])*s+hq+isum(I(self.qsecond[a,j])*self.outer.D[j] for j in range(2))
            nd.append(float(dd.h));nh.append(float(hh.h))
        R,d,h=mob_bounds(R,nd,nh,-self.ret);s=I(matbound(self.M))
        R,d,h=mob_bounds(float((I(R)*s).h),[float((I(k)*s).h) for k in d],[float((I(k)*s).h) for k in h],self.ret)
        self.hessian=np.array([float((I(k)*self.scale).h) for k in h])

    def at(self,z):
        z=box(z);q=z+self.disp.at(z)+self.shift
        v=linear(mob(self.core.at(z),self.b)+self.normal.at(z),self.L)+self.outer.at(q)
        return self.scale*mob(linear(mob(v,-self.ret),tr(self.M)),self.ret)

    def positive_chart(self):
        c=self.disp;der=[Spline(c.first[i],(4,5) if i==0 else (5,4)) for i in range(2)]
        initial=32;P=np.stack(np.meshgrid(np.arange(initial),np.arange(initial),indexing='ij'),-1).reshape(-1,2)
        n=initial;good=0;minimum=np.inf
        while len(P):
            bad=[]
            for k in range(0,len(P),3000):
                pts=P[k:k+3000];z=I((pts+.5)/n);J=[]
                for i in range(2):
                    val=der[i].at(z)+np.eye(2)[i]
                    a=np.max(c.second[i][0].mag(),axis=(0,1));b=np.max(c.second[i][1].mag(),axis=(0,1))
                    J.append(val.expand((I(a)+I(b))/(2*n)))
                det=J[0][:,0]*J[1][:,1]-J[0][:,1]*J[1][:,0]
                ok=det.l>0
                if np.any(ok):minimum=min(minimum,float(det.l[ok].min()))
                good+=int(ok.sum())
                if np.any(~ok):bad.extend(pts[~ok])
            if not bad:return dict(leaves=good,minimum_lower=minimum,maximum_grid=n)
            if n>=8192:raise ArithmeticError(('unresolved true harmonic coordinate',n,len(bad)))
            p=np.asarray(bad);P=np.vstack([2*p+[i,j] for i in (0,1) for j in (0,1)]);n*=2


class Node:
    def __init__(self,P):
        self.lo=P.min(0);self.hi=P.max(0);self.P=P;self.a=None;self.b=None
    def split(self):
        if self.a is None:
            axis=int(np.argmax(self.hi-self.lo));m=len(self.P)//2;idx=np.argpartition(self.P[:,axis],m)
            self.a,self.b=Node(self.P[idx[:m]]),Node(self.P[idx[m:]])


def integer_diameter(P):
    if np.max(abs(P))>=2**28:raise ArithmeticError('integer distance square may overflow')
    best=0
    for i in np.linspace(0,len(P)-1,13,dtype=int):
        x=P[i]
        for _ in range(4):
            d=np.sum((P-x)**2,axis=1);a=int(np.argmax(d));best=max(best,int(d[a]));x=P[a]
    def bound(a,b):
        d=np.maximum(abs(a.lo-b.hi),abs(a.hi-b.lo));return int(d@d)
    root=Node(P);pending=[(root,root)];visits=0
    while pending:
        a,b=pending.pop();visits+=1
        if bound(a,b)<=best:continue
        if max(len(a.P),len(b.P))<=32:
            v=a.P[:,None]-b.P[None];best=max(best,int(np.sum(v*v,axis=-1).max()));continue
        if a is b:
            a.split();new=[(a.a,a.a),(a.a,a.b),(a.b,a.b)]
        elif len(a.P)>=len(b.P):
            a.split();new=[(a.a,b),(a.b,b)]
        else:
            b.split();new=[(a,b.a),(a,b.b)]
        pending.extend(sorted(new,key=lambda q:bound(*q)))
    return best,visits


def main():
    path=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    R=[dict(np.load(path/f'forward-coordinates-and-all-composed-physical-endpoint-fields-{j}.npz')) for j in (0,1)]
    F=[Map(r) for r in R];charts=[f.positive_chart() for f in F]
    end=F[1].at(R[1]['witness_raw_points']);lo=float(normlast(end[0]-end[1]).l)
    hsum=float(isum(I(h) for h in F[0].hessian).h)
    # Use the independently measured endpoint only to size a grid, never in a bound.
    n=2**int(np.clip(np.ceil(np.log2(np.sqrt(hsum/(4*.00145)))),7,10))
    denom=2**23;points=[];error=0.
    for k in range(0,n*n,2048):
        block=np.arange(k,min(n*n,k+2048));x=np.stack([block//n,block%n],axis=1)/n
        Y=F[0].at(x);P=np.rint(.5*(Y.l+Y.h)*denom).astype(np.int64)
        error=max(error,radius(Y-I(P)/denom));points.append(P)
        if k and k%(2048*64)==0:print('complete Cartesian support of original physical endpoint',k,n*n,flush=True)
    sq,visits=integer_diameter(np.vstack(points))
    # Converting a potentially large exact integer to binary64 for sqrt requires a separate outward step.
    sampled=I(down(float(sq)),up(float(sq)));dgrid=up(np.sqrt(sampled.h))/denom
    interpolation=float((I(hsum)/(8*n*n)).h)
    upper=float((I(dgrid)+2*(I(interpolation)+error)).h);haus=float(((I(lo)-upper)/2).l)
    row=dict(raw_global_charts=charts,initial_pure_hessian_upper=F[0].hessian.tolist(),sample_grid=n,
             integer_scale=denom,integer_squared_diameter=sq,integer_pair_box_visits=visits,
             maximum_physical_rounding=error,bilinear_shape_error=interpolation,initial_diameter_upper=upper,
             terminal_true_chord_lower=lo,unmarked_Hausdorff_motion_lower=haus)
    if haus<=0:raise ArithmeticError(('no unmarked motion bound',row))
    (out/'entire-corrected-torus-forward-chart-diameter-and-unmarked-image-motion.json').write_text(json.dumps(row))
    print('directed complete physical endpoints and unmarked image motion from the two actual images',row,flush=True)


if __name__=='__main__':main()
