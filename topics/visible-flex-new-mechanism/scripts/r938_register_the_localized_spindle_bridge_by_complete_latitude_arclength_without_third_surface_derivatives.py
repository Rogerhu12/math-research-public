"""One C2 material angle from normalized partial lengths of the actual complete spatial latitudes."""
import numpy as np
from scipy.interpolate import BPoly
import r938_optimize_one_physical_bridge_against_its_two_complete_tangent_averages as old


def periodic_primitive(y):
    n=y.shape[-1];k=np.arange(n//2+1);F=np.fft.rfft(y,axis=-1,norm='forward')
    F[...,1:]/=1j*k[1:];F[...,0]=0
    if n%2==0:F[...,-1]=0
    values=np.fft.irfft(F,n=n,axis=-1,norm='forward')
    return values-values[...,:1]+np.mean(y,axis=-1)[...,None]*(2*np.pi*np.arange(n)/n)


def fractions(W):
    _,T,U,TT,TU,UU=W
    w=np.linalg.norm(U,axis=-1);e=U/w[...,None]
    if np.min(w)<=1.e-8:raise ArithmeticError('An angular tangent vanished')
    wt=old.dot(e,TU);cur=(UU-e*old.dot(e,UU)[...,None])/w[...,None]
    integral=(old.dot(TU,TU)-wt*wt)/w-old.dot(cur,TT)
    end=old.dot(e,TT);p=w.mean(axis=-1,keepdims=True)
    a=periodic_primitive(w)/p
    at=(periodic_primitive(wt)-a*wt.mean(axis=-1,keepdims=True))/p
    att=(periodic_primitive(integral)+end-end[...,:1]-a*integral.mean(axis=-1,keepdims=True)
         -2*at*wt.mean(axis=-1,keepdims=True))/p
    a=a-2*np.pi*np.arange(w.shape[1])/w.shape[1]
    return np.stack((a,at,att),axis=1)


def collar_mask(t,L,w):
    # Exactly constant on open inner and outer collars.
    dist=np.minimum(t,L-t)
    h=w*L
    y=np.clip((dist-.4*h)/(.6*h),0,1);d=.6*h
    m=y**3*(10+y*(-15+6*y))
    dm=30*y*y*(1-y)**2*np.where(t<L/2,1.,-1.)/d
    ddm=60*y*(1-y)*(1-2*y)/d**2
    return m,dm,ddm


class Clock:
    def __init__(self,t,coeffs,scale=1.):
        self.t=t;self.coeffs=coeffs;self.scale=scale
        self.b=BPoly.from_derivatives(t,coeffs);self.k=np.arange(coeffs.shape[-1])
        self.der=[self.b,self.b.derivative(),self.b.derivative(2)]

    @classmethod
    def fit(cls,t,W,L,modes,collar,certificate_angles,lower):
        a=fractions(W)
        m,mt,mtt=(x[:,None] for x in collar_mask(t,L,collar))
        jet=np.stack((m*a[:,0],m*a[:,1]+mt*a[:,0],m*a[:,2]+2*mt*a[:,1]+mtt*a[:,0]),axis=1)
        c=np.fft.rfft(jet,axis=-1,norm='forward')[...,:modes+1]
        full=c.copy();c=c.copy()
        c[...,::2]=1j*c[...,::2].imag;c[...,1::2]=0;c[...,0]=0
        if t[0]!=0 or t[-1]!=L or not np.all(np.diff(t)>0) or np.any(c[[0,1,-2,-1]]!=0):
            raise ValueError('Clock requires two zero jet stations at each physical boundary for exact open collars')
        o=cls(t,c)
        n=certificate_angles
        if not n>4*modes or not W.shape[2]>2*modes:raise ValueError('Insufficient angular comparison resolution')
        k=o.k;bern=o.b.c.reshape(-1,len(k))
        # For each radial Bernstein ordinate, interpolate the full angle derivative between two grid endpoints.
        # The omitted second-derivative remainder of that first derivative is at most h^2 ||a_vvv||/8.
        vv=np.fft.irfft(bern*(1j*k),n=n,axis=-1,norm='forward')
        loss=(2*np.pi/n)**2/8*(2*np.sum(abs(bern)*k**3,axis=-1))
        low=float(np.min(vv.min(axis=-1)-loss))
        o.scale=min(1.,(1-lower)/max(-low,1e-30))
        sampling=t[np.max(abs(c),axis=(1,2))==0].tolist()
        return o,dict(unscaled_minimum_slope_estimate=1+low,scale=o.scale,
            final_minimum_slope_estimate=1+o.scale*low,minimum_angular_speed=float(np.min(np.linalg.norm(W[2],axis=-1))),
            forbidden_coefficient_l1=float(np.max(np.sum(abs(full-c),axis=-1))),zero_knot_samples=sampling,
            scope='Bernstein in physical t and a second angular derivative bound for the stated finite clock, evaluated in binary64.')

    def at(self,t,v,amount=1.):
        t=np.atleast_1d(t);v=np.asarray(v)
        if v.ndim==1:v=np.broadcast_to(v,(len(t),len(v)))
        out=np.zeros((6,*v.shape));k=self.k
        # Limit working storage for the nonuniform angular evaluation.
        for i,ti in enumerate(t):
            E=2*np.exp(1j*v[i,:,None]*k);E[:,0]=1
            for h,(r,j) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                out[h,i]=(E@(self.der[r](ti)*(1j*k)**j)).real*(self.scale*amount)
        out[0]+=v;out[2]+=1
        if not np.all(np.isfinite(out)) or np.min(out[2])<=0:raise ValueError('Nonpositive or nonfinite material clock')
        return out

    def inverse(self,t,u,amount):
        u=np.asarray(u);v=np.broadcast_to(u,(len(t),len(u))).copy()
        lo=np.zeros_like(v);hi=lo+2*np.pi
        for _ in range(45):
            Q=self.at(t,v,amount);e=Q[0]-u
            if np.max(abs(e))<3.e-13:break
            active=abs(e)>1.e-13
            lo=np.where(active&(e<0),v,lo);hi=np.where(active&(e>0),v,hi)
            prop=v-e/Q[2]
            v=np.where(active,np.where((lo<prop)&(prop<hi),prop,(lo+hi)/2),v)
        Q=self.at(t,v,amount)
        if np.max(abs(Q[0]-u))>=1.e-11:raise ArithmeticError('Original physical label inversion failed')
        return v,Q


def inverse_jet(Q):
    _,qt,qu,qtt,qtu,quu=Q
    vt=-qt/qu;vu=1/qu
    return vt,vu,-(qtt+2*qtu*vt+quu*vt**2)/qu,-(qtu+quu*vt)*vu/qu,-quu*vu**2/qu


def compose(W,Q):
    X,T,U,A,M,C=W;a,b,c,d,e=(v[...,None] for v in inverse_jet(Q))
    return np.stack((X,T+a*U,b*U,A+2*a*M+a*a*C+c*U,b*M+a*b*C+d*U,b*b*C+e*U))


class RegisteredSpace:
    """Use original spatial samples v with the exact Jacobian dTheta, retaining both label systems."""
    def __init__(self,S,clock,amount):
        self.raw=S;self.t=S.t;self.u=S.u;self.L=S.L;self.size=S.size
        self.nr,self.na=S.nr,S.na;self.pieces=S.pieces;self.base_pole=S.base_pole
        self.q=clock.at(S.L*S.t,S.u,amount)
        self.weights=self.q[2]*S.w
        if np.max(abs(np.sum(self.weights,axis=1)-1))>1e-11:raise ValueError('Source quadrature aliases the total clock degree')
        self.donor_k=S.donor_k
        self.base=compose(S.base,self.q);self.height=compose(S.height,self.q)
        self.mats=[]
        for A in S.mats:
            raw=A.reshape(6,S.nr,S.na,-1)
            self.mats.append(compose(raw,self.q).reshape(6,S.nr*S.na,-1))
        self.hh=self.height.reshape(6,-1,3)

    def state(self,x):
        return compose(self.raw.state(x),self.q)

    world=old.Space.world

    def means(self,T,U):
        ids=np.arange(self.nr*self.na)
        A=self.world(1,ids,T.reshape(-1,3)).reshape(self.nr,self.na,-1)
        B=self.world(2,ids,U.reshape(-1,3)).reshape(self.nr,self.na,-1)
        return np.einsum('suk,su->sk',A,self.weights),np.einsum('suk,su->sk',B,self.weights)
