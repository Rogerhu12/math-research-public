"""Exact spindle core in the frozen long-polar metric and registered endpoint tests on its remaining annulus."""
import itertools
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


class AnnularGate:
    """Every tested ray uses the same sign on any one positive-K component."""
    def __init__(self,w,r,u,B,n):
        self.u=u;self.r=r;self.B=B;bd=Boundary(w.sh,u)
        self.X=bd.X;self.F=bd.end
        v=(np.arange(n)+.5)/n;x=r+(1-r)*v
        _,_,K=w.g.geometry(x);q=w.g.jet(x*x)[0];ds=(1-r)/(n*q);self.L=sum(ds)
        self.K=K;self.ds=ds;pos=K>0
        if np.max(abs(K))>=B*B or min(q)<=0:raise ValueError('The selected radial metric violates the prescribed pointwise budget')
        edges=np.flatnonzero(pos&~np.r_[False,pos[:-1]])
        groups=np.cumsum(pos&~np.r_[False,pos[:-1]])-1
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
        return dict(remaining_length=self.L,positive_components=len(self.ref[0][0]),winning=cases[j],all_signs=cases)
