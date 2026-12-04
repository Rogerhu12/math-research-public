"""Vary one radial graph with a common physical length on precisely the two mirror meridians."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import brentq
import r938_construct_nonconvex_wide_meridians_at_one_common_physical_length_from_the_two_true_hard_graphs as G

def harmonics(phi,degree,order):
    k=2*np.arange(degree+1)
    return k[:,None]**order*np.cos(k[:,None]*phi[None,:]+order*np.pi/2)

def card(phi,order):
    v=2**order*np.cos(2*phi+order*np.pi/2)/2
    return np.stack(((.5 if order==0 else 0.)+v,(.5 if order==0 else 0.)-v))

class Family:
    def __init__(self,seed,controls,degree,order):
        self.seed=seed;self.degree=degree;self.axes=np.array([0.,np.pi/2])
        self.knots=np.linspace(0,1,controls-4)
        self.bs=BSpline(np.r_[np.zeros(5),self.knots,np.ones(5)],np.eye(controls)[:,3:-3],5)
        self.nrad=controls-6;self.nshape=self.nrad*(degree+1);self.size=self.nshape+2
        br=np.unique(np.r_[self.knots,seed.B.knots,seed.end_width,1-seed.end_width])
        x,w=np.polynomial.legendre.leggauss(order);width=np.diff(br)
        self.x=(br[:-1,None]+width[:,None]*(1+x)/2).ravel();self.weights=(width[:,None]*w/2).ravel()
        self.axes_data=seed.data(self.axes)
        self.bprime=seed.B(self.x,1)
        self.base_x=seed.base(self.x,1)@self.axes_data['co'][:,0]
        self.F=np.einsum('ij,ka->aikj',self.bs(self.x,1),harmonics(self.axes,degree,0)).transpose(0,1,3,2).reshape(2,len(self.x),self.nshape)

class Model(G.World):
    def __init__(self,family,v):
        f=self.family=family;seed=self.seed=f.seed;self.v=np.asarray(v);self.cache={}
        self.P=seed.P;self.Q=seed.Q;self.edges=seed.edges;self.B=seed.B;self.end_width=seed.end_width
        self.target=seed.target+self.v[-2];self.release=self.v[-1]
        self.c=self.v[:-2].reshape(f.nrad,f.degree+1)
        self.ra=[];self.df=[];self.slope=[]
        for i in range(2):
            dr=f.base_x[:,i]+f.F[i]@self.v[:-2]
            D=f.axes_data['D'][0,i];edge=f.axes_data['edge_lengths'][i]
            def derivative(a):
                g=dr+a*f.bprime
                return f.weights@(f.bprime*g/np.hypot(D,g))
            def residual(a):return edge+f.weights@np.hypot(D,dr+a*f.bprime)-self.target
            wr=1.
            while wr<32 and (derivative(-wr)>=0 or derivative(wr)<=0):wr*=2
            amin=brentq(derivative,-wr,wr,xtol=2e-14)
            if residual(amin)>=-1e-11:raise ValueError('Requested common length is below a regular mirror branch')
            right=amin+.125
            while right-amin<32 and residual(right)<=0:right=amin+2*(right-amin)
            a=brentq(residual,amin,right,xtol=2e-14);slope=derivative(a)
            if slope<=1e-7:raise ValueError('Singular mirror length root')
            g=dr+a*f.bprime
            self.ra.append(a);self.slope.append(slope)
            self.df.append(np.r_[-(f.weights*g/np.hypot(D,g))@f.F[i]/slope,1/slope,0.])
        self.ra=np.array(self.ra);self.df=np.array(self.df)
    def base(self,x,i):
        return np.column_stack((self.seed.base(x,i),self.family.bs(x,i)))
    def data(self,phi):
        key=phi.tobytes()
        if key in self.cache:return self.cache[key]
        f=self.family;d=self.seed.data(phi);amp=[];extra=[]
        for j in range(3):
            factor=2 if j==2 else 1
            weights=card(phi,j)/factor
            remainder=d['amp'][j]-f.axes_data['amp'][0]@weights
            amp.append((1-self.release)*remainder+self.ra@weights)
            extra.append(self.c@harmonics(phi,f.degree,j)/factor)
        result=dict(d,amp=np.stack(amp),co=np.vstack((d['co'],np.stack(extra,axis=1))))
        self.cache[key]=result;return result
    def columns(self,x,phi,position_only=False):
        f=self.family;seed=self.seed;d=seed.data(phi)
        e=np.column_stack((np.cos(phi),np.sin(phi),np.zeros_like(phi)))
        u=np.column_stack((-e[:,1],e[:,0],e[:,2]))
        def radial(i,j):
            cards=card(phi,j);roots=self.df.T@cards
            roots[-1]-=(2 if j==2 else 1)*d['amp'][j]-f.axes_data['amp'][0]@cards
            result=seed.B(x,i)[None,:,None]*roots[:,None,:]
            free=np.einsum('xi,kp->ikxp',f.bs(x,i),harmonics(phi,f.degree,j))
            result[:-2]+=free.reshape(f.nshape,len(x),len(phi));return result
        r=radial(0,0)
        def vec(v,vv):return v[:,:,:,None]*vv
        X=vec(r,e)
        if position_only:return X.reshape(f.size,-1,3)
        rx=radial(1,0);ru=radial(0,1)
        return np.stack((X,vec(rx,e),vec(ru,e)+vec(r,u),vec(radial(2,0),e),
                         vec(radial(1,1),e)+vec(rx,u),vec(radial(0,2)-r,e)+vec(2*ru,u)),axis=1).reshape(f.size,6,-1,3)
