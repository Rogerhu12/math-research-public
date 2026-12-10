"""Actual signed rigid-motion budgets for the endpoint supports of the certified physical torus."""
from fractions import Fraction
import numpy as np
from flint import arb
from forward_bounds import I,Spline,stack
from actual_integrable_bent_cylinder_torus_step import context_at
from true_compact_disks_and_initial_diameter import tick_array,anchored_weight
from endpoint_conformal_proof import DEN as WORLD_DEN
from protect_tensor_peaks_and_move_actual_marked_periods import DEN


def hull(a,b):
    lo=a.lower();hi=b.upper()
    return arb((lo+hi)/2,(hi-lo)/2)


def av(v):
    if isinstance(v,Fraction):return arb(v.numerator)/v.denominator
    return arb(float(v))


def midpoint(a):return np.vectorize(lambda x:float(x.mid()),otypes=[float])(a)
def norm(x):return sum(v*v for v in x).sqrt()
def unit(x):
    d=norm(x)
    if not d>0:raise ArithmeticError('zero conormal in an endpoint box')
    return np.asarray([v/d for v in x],object)


def transform(Z,b):
    w=1-2*sum(v*g for v,g in zip(Z,b))+sum(v*v for v in Z)*sum(g*g for g in b)
    if not w>0:raise ArithmeticError('true endpoint pole denominator')
    return (Z-sum(v*v for v in Z)*b)/w,w


def gauss_basis(n,md):
    res=[]
    for d,i,j,k in md:
        d=int(d);a=unit(np.asarray([arb(int(i)),arb(int(j)),arb(int(k))],object))
        u=sum(x*y for x,y in zip(n,a))
        res.append(a*u**(d-1)/(d-1)-n*u**d/d)
    return np.asarray(res,object).T


def world_marks(A,labels,k,md,raw_only=False):
    B=A.B;t=0. if k==0 else 1.;cfg=context_at(B.g,B.ts,t,B.layers)
    mask=np.asarray(cfg['locks'].q);rad=float(cfg['locks'].radius);layers=[]
    def add(bank,den,anchored):
        ctrl=tick_array(bank)
        for ax in (0,1):
            S=Spline(I(ctrl[:,:,ax:ax+1])/int(den))
            layers.append((ax,S,S.at(I(mask))[:,0] if anchored else None))
    for nodes,c in cfg['extra']:
        if nodes[k]!=t:raise ArithmeticError('wrong endpoint of physical shear')
        add(c[k],cfg['chart_den'],True)
    if (cfg['chart']['nodes'][k]!=t or cfg['c']['time'][k]!=t or cfg['f']['shift_time'][k]!=t):
        raise ArithmeticError('wrong global endpoint of physical registration')
    for c in cfg['chart']['layers']:add(c[k],cfg['chart']['denominator'],False)
    add(cfg['c']['chart'][cfg['ix']][k],cfg['c']['chart_denominator'],False)
    exact=[(Fraction(i//29,25),Fraction(i%29,29)) for i in labels]
    z=np.asarray(exact,float);z=I(np.nextafter(z,-np.inf),np.nextafter(z,np.inf))
    for ax,S,locks in layers:
        d=S.at(z)[:,0]
        if locks is not None:
            for j,p in enumerate(mask):d=d-anchored_weight(z,p,rad)*locks[j]
        coord=[z[:,0],z[:,1]];coord[ax]=coord[ax]+d;z=stack(coord)
    z=z+I(np.asarray(cfg['f']['registered_shift'][k]))
    raw=Spline(I(B.K[k])/WORLD_DEN)
    def intervals(Q):
        return np.array([[hull(arb(float(lo)),arb(float(hi))) for lo,hi in zip(row,col)] for row,col in zip(Q.l,Q.h)],object)
    x=intervals(raw.at(z));d=[]
    b=np.array([arb(int(y))/int(B.g['maps']['denominator']) for y in tick_array(B.g['maps']['centers'][k])],object)
    s=hull(arb(B.proof['physical_s0'][0]),arb(B.proof['physical_s0'][1]))
    if k:s*=hull(arb(B.proof['relative_scales'][0]),arb(B.proof['relative_scales'][1]))
    if raw_only:return np.array([s*transform(X,b)[0] for X in x],object)
    for j in (0,1):
        step=2**-16;v=np.eye(2)[j]*step
        # A central difference of position plus the global second derivative bound is valid at the exact unknown z.
        der=(raw.at(z+I(v))-raw.at(z-I(v)))/(2*step)
        der=der.expand(I(raw.H[j][j])*step/2)
        d.append(intervals(der))
    AA=np.asarray([[arb(int(i==j)) for j in range(3)] for i in range(3)],object)
    if A.h>=0:
        axes=A.bank['direction_vectors'];ticks=A.bank['affine_ticks'][k]
        for a,w in zip(axes,ticks):
            v=np.asarray([av(x) for x in a],object)
            AA+=np.outer(v,v)*(arb(int(w))/DEN)
    y=[];basis=[];normal=[]
    for i,X in enumerate(x):
        Y,w=transform(X,b)
        def tangent(V):
            s0=sum(v*z for v,z in zip(V,X));g=sum(v*z for v,z in zip(V,b))
            return ((V-2*s0*b-Y*(2*sum(v*v for v in b)*s0-2*g))/w)@AA
        n=unit(np.cross(tangent(d[0][i]),tangent(d[1][i])))
        pos=(Y@AA)*s
        if A.h>0:
            a0=[arb(int(v))/DEN*A.h for v in A.bank['ticks'][k]]
            pos=pos+gauss_basis(n,A.bank['modes'])@np.array(a0,object)
        y.append(pos);basis.append(gauss_basis(n,md));normal.append(n)
    actual_x,_,actual_n,_=A.query(t,np.asarray(exact,float))
    for x0,numeric in zip(y,actual_x):
        if any(abs(v-av(z)).lower()>arb('0.0000002') for v,z in zip(x0,numeric)):
            raise ArithmeticError('directed endpoint position disagrees with the registered world chart')
    for n0,numeric in zip(normal,actual_n):
        if any(abs(v-av(z)).lower()>arb('0.0000002') for v,z in zip(n0,numeric)):
            raise ArithmeticError('directed endpoint normal disagrees with the registered six-jet chart')
    return np.asarray(y,object),np.asarray(basis,object)


def quaternion(q):
    q=np.asarray(q);s=q[0];v=q[1:]
    A=(s*s-v@v)*np.eye(3,dtype=q.dtype)+2*np.outer(v,v)
    skew=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]],dtype=q.dtype)
    return A+2*s*skew


def forms(X,Y,U,V,w,sg):
    wx=w[:,None];X=X-(wx*X).sum(axis=0);Y=Y-(wx*Y).sum(axis=0)
    U=U-(w[:,None,None]*U).sum(axis=0);V=V-(w[:,None,None]*V).sum(axis=0)
    f=[]
    for i in range(4):
        for j in range(i,4):
            q=np.eye(4,dtype=np.int64)[i].copy()
            if i!=j:q[j]+=1
            Q=quaternion(q);Q[:,2]*=sg
            normq=q@q;XQ=X@Q.T
            base=(wx*(normq*(X*X+Y*Y)-2*Y*XQ)).sum()
            a=(w[:,None,None]*2*(normq*X-Y@Q)[:,:,None]*U).sum(axis=(0,1))
            b=(w[:,None,None]*2*(normq*Y-XQ)[:,:,None]*V).sum(axis=(0,1))
            f.append((i,j,np.r_[base,a,b]))
    out=np.zeros((4,4,len(f[0][2])),dtype=X.dtype)
    for i,j,v in f:
        if i==j:out[i,j]=v
    for i,j,v in f:
        if i!=j:out[i,j]=out[j,i]=(v-out[i,i]-out[j,j])/2
    return out


def verified(K,want):
    m=K.copy()
    for j in range(4):m[j,j]-=want**2
    for j in range(4):
        if not m[j,j]>0:return False
        for i in range(j+1,4):
            for k in range(i,4):
                m[i,k]-=m[i,j]*m[k,j]/m[j,j]
                m[k,i]=m[i,k]
    return True


class Motion:
    def __init__(self,A,md):
        self.forms=[];self.data=[];self.hulls=[];self.md=md;self.size=len(md)
        paid=A.B.proof['signed']
        for sg,old in zip((1,-1),paid):
            labels=list(map(int,old['labels']));w=np.array([av(v) for v in old['weights']],object);w=w/sum(w)
            X,U=world_marks(A,labels,0,md);Y,V=world_marks(A,labels,-1,md)
            F=forms(X,Y,U,V,w,sg);self.data.append((X,Y,U,V,w,sg));self.forms.append(midpoint(F))
            self.hulls.append([float(max(x.rad() for x in X.flat)),float(max(y.rad() for y in Y.flat)),float(max(u.rad() for u in U.flat)),float(max(v.rad() for v in V.flat))])
            self.audit(X,Y,U,V,w,sg,F)
    @staticmethod
    def audit(X,Y,U,V,w,sg,F):
        X=midpoint(X);Y=midpoint(Y);U=midpoint(U);V=midpoint(V);w=midpoint(w);w/=w.sum()
        q=np.array([1.,2.,2.,4.])/5.;R=quaternion(q);R[:,2]*=sg
        a=.011*np.cos(np.arange(U.shape[-1])*.736);b=.009*np.sin(np.arange(V.shape[-1])*.931+.54)
        def variance(x):
            xc=x-(w[:,None]*x).sum(axis=0)
            return (w[:,None]*xc**2).sum()
        increment=V@b-(U@a)@R.T
        direct=variance(Y-X@R.T+increment)
        weights=np.r_[1.,a,b]
        tangent=q@(forms(X,Y,U,V,w,sg)@weights)@q
        iq=np.asarray([av(x) for x in q],object);iw=np.asarray([av(x) for x in weights],object)
        enclosure=iq@(F@iw)@iq
        tolerance=1e-9*(1.+direct)
        if abs(direct-tangent-variance(increment))>tolerance or abs(enclosure-av(tangent)).lower()>av(tolerance):
            raise ArithmeticError('quaternion cone disagrees with the direct centered marked error')
    def cuts(self,initial,terminal,d):
        result=[]
        for f in self.forms:
            v=np.r_[1.,initial,terminal];z,Q=np.linalg.eigh(f@v)
            a=np.einsum('i,ijm,j->m',Q[:,0],f,Q[:,0])
            result.append((float(d*d-z[0]),-a[1:1+self.size],-a[1+self.size:]))
        return result
    def exact(self,initial,terminal,gain,cap):
        c=np.asarray([arb(int(v))/DEN*gain for v in initial],object)
        e=np.asarray([arb(int(v))/DEN*gain for v in terminal],object);out=[]
        for X,Y,U,V,w,sg in self.data:
            x=X+(U@c);y=Y+(V@e)
            empty=np.empty((len(w),3,0),dtype=object)
            K=forms(x,y,empty,empty,w,sg)[:,:,0]
            lo=0;hi=10000000
            while lo+1<hi:
                mid=(lo+hi)//2
                if verified(K,arb(mid)/10000000*cap):lo=mid
                else:hi=mid
            out.append(str(arb(lo)/10000000))
        return out
