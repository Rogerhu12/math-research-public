"""Exact spindle core in the frozen long-polar metric and registered endpoint tests on its remaining annulus."""
import itertools
from fractions import Fraction
from functools import lru_cache
from math import gcd,lcm
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.special import ellipeinc
from r938_select_one_regular_pole_and_two_true_mirror_meridians_from_an_entire_registered_waist_rim import Boundary,lift
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import ORD,TAU,norm


class Jet:
    """Value and symmetric r,u derivatives through order two, with ordinary broadcasting."""
    __array_priority__=1000
    def __init__(self,v,r=0.,u=0.,rr=0.,ru=0.,uu=0.):self.t=(v,r,u,rr,ru,uu)
    def __add__(self,y):
        if not isinstance(y,Jet):y=Jet(y)
        return Jet(*(a+b for a,b in zip(self.t,y.t)))
    __radd__=__add__
    def __neg__(self):return Jet(*[-x for x in self.t])
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        if not isinstance(y,Jet):return Jet(*(y*x for x in self.t))
        a,b,c,d,e,f=self.t;g,h,i,j,k,l=y.t
        return Jet(a*g,b*g+a*h,c*g+a*i,d*g+2*b*h+a*j,e*g+b*i+c*h+a*k,f*g+2*c*i+a*l)
    __rmul__=__mul__
    def compose(self,value,d1,d2):
        _,r,u,rr,ru,uu=self.t
        return Jet(value,d1*r,d1*u,d1*rr+d2*r*r,d1*ru+d2*r*u,d1*uu+d2*u*u)
    def power(self,p):
        x=self.t[0]
        return self.compose(x**p,p*x**(p-1),p*(p-1)*x**(p-2))
    def __truediv__(self,y):return self*y.power(-1) if isinstance(y,Jet) else self*(1/y)
    def sin(self):
        x=self.t[0];return self.compose(np.sin(x),np.cos(x),-np.sin(x))
    def cos(self):
        x=self.t[0];return self.compose(np.cos(x),-np.sin(x),-np.cos(x))
    def argument(self):
        x=self.t[0];q=self.compose(np.log(x),1/x,-1/(x*x))
        return Jet(*(np.imag(a) for a in q.t))
    def Z(self,h):
        x=self.t[0];d=np.sqrt(1-x*x);b=np.sqrt(1-h*h*x*x)
        return self.compose(ellipeinc(np.arcsin(x),h*h),b/d,x*(1-h*h)/(b*d**3))


class Core:
    def __init__(self,g,height,h,psi,twist):
        self.g=g;self.H=height;self.h=h;self.psi=psi;self.turn=psi+twist
        self.S=1/np.sqrt(4*g.a*g.b);self.rate=np.sqrt(g.b/g.a)

    def raw(self,r,u):
        rr=Jet(np.asarray(r)[:,None],r=1.);uu=Jet(np.asarray(u)[None,:]-self.psi,u=1.)
        t=rr*self.rate
        sa=(2*t)/(1+t*t);ca=(1-t*t)/(1+t*t)
        z=sa*uu.sin();d=(1-z*z).power(.5)
        ph=(ca+1j*(sa*uu.cos())).argument()/self.h
        x=self.S*self.h*d*ph.sin();y=self.S*z.Z(self.h)
        X=x*np.cos(self.turn)-y*np.sin(self.turn)
        Y=x*np.sin(self.turn)+y*np.cos(self.turn)
        Z=self.H+self.S*self.h*(d*ph.cos()-1)
        return np.stack([np.stack(np.broadcast_arrays(*q),axis=-1) for q in zip(X.t,Y.t,Z.t)])

    def physical(self,r,u,analytic_extension=False):
        W=self.raw(r,u)
        if not analytic_extension and np.max(r)**2>self.g.cut+1e-13:raise ValueError('Outside the exact constant-K core')
        q,d,_=self.g.jet(np.asarray(r)**2)
        q=q[:,None,None];dq=(2*np.asarray(r)*d)[:,None,None]
        return np.stack((W[0],-q*W[1],W[2],q*q*W[3]+q*dq*W[1],-q*W[4],W[5]))

    def boundary(self,r,u):
        Z=self.physical(np.array([r]),u)[:,0]
        p=self.g.geometry(np.array([r]))[0][0];e=Z[2]/p;T=-Z[1];N=np.cross(e,T)
        return Z[0],np.stack((e,T,N),axis=2)


def primitive(seq):
    f=list(map(Fraction,seq))
    while len(f)>1 and f[-1]==0:f.pop()
    den=lcm(*(x.denominator for x in f))
    ints=[int(x*den) for x in f];div=gcd(*ints) or 1
    return [Fraction(x//div) for x in ints]


def peval(seq,t):
    x=Fraction(0)
    for c in reversed(seq):x=x*t+c
    return x


@lru_cache(maxsize=8)
def curvature_chambers(a,b,cut,bump,co):
    # Use exact rational arithmetic for the mathematical polynomial of the frozen dyadic
    # coefficients on y=(r²-cut)/(1-cut). Only the subsequent frame integrals are sampled.
    F=Fraction.from_float
    a,b,c,k=map(F,(a,b,cut,bump));w=1-c
    q=[a+b*c,b*w,Fraction(0),Fraction(0),Fraction(0),*map(F,co),Fraction(0)]
    for i,j in enumerate((1,-3,3,-1),5):q[i]+=200*k*j
    d=[(i+1)*v/w for i,v in enumerate(q[1:])];dd=[(i+1)*v/w for i,v in enumerate(d[1:])]
    def conv(f,g):
        ans=[Fraction(0)]*(len(f)+len(g)-1)
        for i,t in enumerate(f):
            for j,v in enumerate(g):ans[i+j]+=t*v
        return ans
    factor=d.copy()
    for i,t in enumerate(dd):factor[i]+=c*t;factor[i+1]+=w*t
    P=conv(q,factor);dw=conv([c,w],conv(d,d))
    for i,t in enumerate(dw):P[i]-=t
    P=primitive(P)
    if not peval(P,0) or not peval(P,1):raise ValueError('A curvature zero is at a transition endpoint')
    st=[P,primitive([i*t for i,t in enumerate(P) if i])]
    while any(st[-1]):
        x=st[-2].copy();g=st[-1]
        while len(x)>=len(g) and any(x):
            n=len(x)-len(g);coef=x[-1]/g[-1]
            for i,t in enumerate(g):x[i+n]-=coef*t
            while len(x)>1 and not x[-1]:x.pop()
        if not any(x):break
        st.append(primitive([-t for t in x]))
    def variations(t):
        vals=[peval(f,t) for f in st];sg=[x>0 for x in vals if x]
        return sum(a!=b for a,b in zip(sg,sg[1:]))
    roots=[];todo=[(Fraction(0),Fraction(1))]
    while todo:
        left,right=todo.pop();count=variations(left)-variations(right)
        if count==0:continue
        if count==1 and right-left<2**-46:
            roots.append((left,right));continue
        mid=(left+right)/2
        j=2
        while peval(P,mid)==0:
            j+=1;mid=(left*(j-1)+right)/j
        todo.extend([(left,mid),(mid,right)])
    roots.sort()
    inside=[Fraction(0),*[b for a,b in roots]];outside=[*[a for a,b in roots],Fraction(1)]
    signs=[1 if peval(P,(l+r)/2)>0 else -1 for l,r in zip(inside,outside)]
    return tuple((str(l),str(r)) for l,r in roots),tuple(signs)


class AnnularGate:
    """Every tested ray uses the same sign on any one positive-K component."""
    def __init__(self,w,r,u,B,n):
        self.u=u;self.r=r;self.B=B;bd=Boundary(w.sh,u)
        self.X=bd.X;self.F=bd.end
        root_boxes,signs=curvature_chambers(float(w.g.a),float(w.g.b),float(w.g.cut),float(w.g.bump),tuple(map(float,w.g.co)))
        self.boxes=root_boxes;self.signs=signs
        roots=[np.sqrt(w.g.cut+(1-w.g.cut)*float((Fraction(l)+Fraction(h))/2)) for l,h in root_boxes]
        limits=[r,*roots,1.];xx=[];dx=[];classes=[]
        for j,(left,right) in enumerate(zip(limits,limits[1:])):
            segments=[left,right];knot=np.sqrt(w.g.cut)
            if left<knot<right:segments=[left,knot,right]
            for l,h in zip(segments,segments[1:]):
                count=max(4,int(np.ceil(n*(h-l)/(1-r))))
                step=(h-l)/count;xx.extend(l+(np.arange(count)+.5)*step)
                dx.extend([step]*count);classes.extend([j]*count)
        x=np.asarray(xx);v=x*0.;group=np.asarray(classes)
        _,_,K=w.g.geometry(x);q=w.g.jet(x*x)[0];ds=np.asarray(dx)/q;self.L=sum(ds)
        self.K=K;self.ds=ds;pos=np.array(signs)[group]>0
        if not np.array_equal(pos,K>0):raise ValueError('Node sign disagrees with the isolated frozen curvature chambers')
        if np.max(abs(K))>=B*B or min(q)<=0:raise ValueError('The selected radial metric violates the prescribed pointwise budget')
        edges=np.flatnonzero(np.asarray(signs)>0)
        positive_number=np.cumsum(np.asarray(signs)>0)-1
        groups=positive_number[group]
        self.ref=[]
        if not len(edges) or not pos[0]:raise ValueError('The inner exact core must lie on the initial positive component')
        if len(edges)>8:raise ValueError('Unresolved positive curvature components')
        for rest in itertools.product((-1.,1.),repeat=len(edges)-1):
            sign=np.array((1.,)+rest)
            mid=np.where(pos,sign[groups]*(B+K/B)/2,0.)
            dev=np.where(pos,(B-K/B)/2,B)
            t=np.cumsum(mid*ds)-mid*ds/2
            R=Rotation.from_rotvec([sum(mid*ds),0.,0.]).as_matrix()
            inc=ds[:,None]*np.stack((0*v,np.cos(t),np.sin(t)),axis=1)
            path=np.cumsum(inc,axis=0)-inc/2
            wt=dev*ds;mass=sum(wt);mu=np.average(path,axis=0,weights=wt)
            V=np.average(np.sum((path-mu)**2,axis=1),weights=wt)
            self.ref.append((sign,self.F@R.T,inc.sum(axis=0),mu,mass,V))

    def read(self,core):
        X0,F0=core.boundary(self.r,self.u)
        D=self.X-X0;chord=norm(D)-self.L
        T0=F0[:,:,1];T1=self.F[:,:,1]
        chord_unit=D/np.maximum(norm(D),1e-12)[:,None]
        headings=np.arccos(np.clip(np.einsum('ij,ij->i',T0,T1),-1,1))
        # Tight integral of the pointwise projection cap from both finite endpoint tangents.
        left=np.arccos(np.clip(np.sum(T0*chord_unit,axis=1),-1,1))
        right=np.arccos(np.clip(np.sum(T1*chord_unit,axis=1),-1,1))
        b=self.B;L=self.L;cross=np.clip((left-right+b*L)/(2*b),0,L)
        def one(a,t):
            w=np.minimum(t,a/b)
            return (np.sin(a)-np.sin(a-b*w))/b+t-w
        turn=norm(D)-one(left,cross)-one(right,L-cross)
        turn_heading=headings-b*L
        starts=lift(F0)
        def peak(a):
            j=int(np.argmax(a));return (float(a[j]),float(self.u[j]))
        cases=[]
        for sg,backs,P,mu,W,V in self.ref:
            A=backs-F0;c=D-backs@P+A@mu
            J=np.concatenate((A,c[:,:,None]/np.sqrt(V)),axis=2)
            excess=np.linalg.svd(J,compute_uv=False)[:,0]-W
            tips=lift(backs);dp=np.clip(np.sum(starts*tips,axis=1),-1.,1.)
            sp0=2*np.arccos(dp)-W;sp1=2*np.arccos(-dp)-W
            spin=sp0 if sp0.max()<sp1.max() else sp1
            vals=dict(joint=peak(excess),lifted_spin=peak(spin),world_chord=peak(chord),
                      endpoint_turn=peak(turn_heading),two_tangent_chord=peak(turn))
            cases.append(dict(signs=sg,peaks=vals,maximum=max(a[0] for a in vals.values()),W=W,V=V))
        j=int(np.argmin([m['maximum'] for m in cases]))
        return dict(remaining_length=self.L,positive_components=len(self.ref[0][0]),winning=cases[j],all_signs=cases,
                    exact_curvature_y_root_brackets=self.boxes,exact_curvature_interval_signs=self.signs)
