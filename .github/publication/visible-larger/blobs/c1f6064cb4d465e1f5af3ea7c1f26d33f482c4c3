"""Actual Cauchy position followed by one quintic Hermite strip into a globally defined, prescribed material rim."""
import numpy as np
from consistent_macro_cauchy_position import vectors
from prescribed_exit_native_hermite import Native

WIDTH={"short-gc":.004,"middle-gc":.024,"long-gc":.052}

HERMITE=np.array([[1.,0.,0.,-10.,15.,-6.],[0.,1.,0.,-6.,8.,-3.],
                  [0.,0.,.5,-1.5,1.5,-.5]])
HERMITE_RATES=[np.polynomial.polynomial.polyder(HERMITE,m=i,axis=1) for i in range(3)]

def correction(data,t,idx,d,order):
    # The same exact scalar quintic multiplies each actual incoming trace.
    # Its value and its derivatives are evaluated without subtracting separately
    # rounded endpoint control combinations to reconstruct acceleration.
    terms=np.polynomial.polynomial.polyval(t,HERMITE_RATES[order].T)
    return sum(d**(k-order)*terms[k,:,None]*data[k][idx] for k in range(3))

def clock(l,w,p,d):
    x=(l-w)/p
    H=x**3*(10-15*x+6*x*x)
    Hp=30*x*x*(1-x)**2
    Hpp=60*x*(1-x)*(1-2*x)
    return x+((d-p)/d)*(H-x),1+(d/p-1)*Hp,(d-p)*Hpp/p**2

class Shoulder:
    def __init__(self,world,side,phase,native):
        self.world=world;self.side=side;self.phase=phase;self.original=native
        self.w=world.width;self.edge=world.edge;self.p=self.edge-self.w
        self._native_view=None
        self.d=float(WIDTH[world.family]);self.radius=(2.,1.)[side];self.sign=1.-2.*side

    def base(self,q,s):
        data=self.world.donor.values(q,self.phase)
        U=vectors(data)
        result=[]
        for j in range(3):
            B=data[6+j]+self.radius*U[j]+s*(self.sign*U[j])
            if j==0:
                B=B.copy();B[...,2]+=self.world.height
            result.append(B)
        return result,[self.sign*u for u in U]

    def edge_data(self,q):
        base,tangent=self.base(np.asarray(q),self.w)
        return [b+self.d*t for b,t in zip(base,tangent)],tangent

    def native_view(self):
        if self._native_view is None:
            self._native_view=Native(self.original(self.side,self.phase))
        return self._native_view

    def incoming(self,q):
        return self.native_view().terminal(q)

    def native_pairs(self,l,q):
        B,U=self.base(q,0.)
        base=np.stack((B[0]+l[:,None]*U[0],U[0],B[1]+l[:,None]*U[1],
                       np.zeros_like(U[0]),U[1],B[2]+l[:,None]*U[2]),axis=1)
        return base+self.native_view().residual(l,q)

    def matching_pairs(self,l,q):
        qa,idx=np.unique(q,return_inverse=True)
        t,sl,sll=clock(l,self.w,self.p,self.d)
        B,U=self.base(qa,self.w);inc=self.incoming(qa)
        pos=[B[k][idx]+(self.d*t)[:,None]*U[k][idx]+correction(inc[k],t,idx,self.d,0) for k in range(3)]
        vel=[U[k][idx]+correction(inc[k],t,idx,self.d,1) for k in range(2)]
        acc=correction(inc[0],t,idx,self.d,2)
        return np.stack((pos[0],sl[:,None]*vel[0],pos[1],sl[:,None]**2*acc+
                sll[:,None]*vel[0],sl[:,None]*vel[1],pos[2]),axis=1)

    @staticmethod
    def straight(C,T):
        return np.stack((C[0],T[0],C[1],0*T[0],T[1],C[2]),axis=1)

    def sample_pairs(self,l,q):
        l,q=np.broadcast_arrays(l,q);shape=l.shape;l=l.ravel();q=q.ravel()
        j=np.empty((len(l),6,3));inside=l<=self.w;edge=l>=self.edge
        if np.any(inside):
            j[inside]=self.native_pairs(l[inside],q[inside])
        if np.any(edge):
            j[edge]=self.straight(*self.edge_data(q[edge]))
        match=~inside&~edge
        if np.any(match):
            j[match]=self.matching_pairs(l[match],q[match])
        return j.reshape(shape+(6,3))

    def native_constraints(self):
        if hasattr(self,"_connections"):return self._connections
        native=self.native_view()
        q=np.sort(np.r_[native.q[:-1],.5*(native.q[1:]+native.q[:-1])])
        zero=np.zeros(len(q));mouth=self.straight(*self.base(q,0.))
        rim=self.straight(*self.edge_data(q))
        values=dict(native_mouth_sixjet=self.native_pairs(zero,q)-mouth,
            native_to_matching_sixjet=self.native_pairs(zero+self.w,q)-self.matching_pairs(zero+self.w,q),
            matching_to_prescribed_rim_sixjet=self.matching_pairs(zero+self.edge,q)-rim)
        data=dict(native.constraints(),boundary_probe_angles=len(q))
        for key,delta in values.items():
            norms=np.linalg.norm(delta,axis=-1);at=np.argmax(norms,axis=0)
            data[key]=norms[at,np.arange(6)].tolist()
            data[key+"_angles"]=q[at].tolist()
        self._connections=data
        return data

    def sample(self,l,q):
        data=self.sample_pairs(np.asarray(l)[:,None],np.asarray(q)[None,:])
        return data[...,0,:],data[...,1,:],data[...,3,:]
