"""One periodic Cartesian bridge from both mirror shapes, with all hard traces rotated in the same labels."""
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import BPoly, BSpline
from scipy.special import comb
from numpy.polynomial.legendre import leggauss


def fourier(u,c,k,b):
    return ((np.exp(1j*np.outer(u,k))*(1j*k)**b)@c).real


def coefficients(y):
    n=len(y);c=np.fft.rfft(y,axis=0)/n
    if n%2:c[1:]*=2
    else:c[1:-1]*=2
    return c


def unique_rims(J,u,read):
    # X, X_s and X_ss are the only primary traces. Use the angular derivatives of those
    # three functions throughout the film. Compare the other independently stored traces.
    if np.max(abs(u-2*np.pi*np.arange(len(u))/len(u)))>2.e-12:raise ValueError('Nonuniform angular rim representation')
    C=[coefficients(J[k]) for k in (0,1,3)];k=np.arange(len(C[0]))
    if read:
        return C,[float(np.max(np.linalg.norm(fourier(u,C[a],k,b)-J[j],axis=1))) for a,b,j in ((0,1,2),(1,1,4),(0,2,5))]
    return C


def hermite_piece(ts,v):
    # v axes: derivative order, radial station, ...
    return BPoly.from_derivatives(ts,np.swapaxes(v,0,1),extrapolate=False)


def polar_series(s,L,model,w,cert,order):
    # The geometric definition below integrates the two unit directions. Only the subsequent
    # piecewise quintic Cartesian surface is used as the actual finite trial map.
    s=np.asarray(s);f=model.decode(w)[2];b=model.s.B
    z=np.array([float(Q(q)) for q in cert['rational_z']]);n=model.n
    def spline(c,j,x):
        return (b(x,nu=j)@c)/L**j
    def angle(x):
        return model.frames[0]+L*((model.s.I(x)-model.s.I(0.))@f.T)
    def frame(x):
        a=angle(x)
        return np.stack((np.sin(a),np.cos(a)),axis=-1),np.stack((np.cos(a),-np.sin(a)),axis=-1)
    # Numeric evaluation of the exact dyadic certificate at every radial location.
    Pc=np.array([[float(Q(q)) for q in row] for row in cert['degree_eleven_p_controls']]).T
    pp=BPoly(Pc,L*model.s.x,extrapolate=False);p,p1,p2,p3=[pp(s,nu=i) for i in range(4)]
    nodes,weights=leggauss(order)
    def integrate(a,b):
        m=.5*(a+b);d=.5*(b-a);coords=(m[...,None]+d[...,None]*nodes)/L
        return d[...,None,None]*np.einsum('...bac,b->...ac',frame(coords)[0],weights)
    knots=model.s.x*L
    jumps=integrate(knots[:-1],knots[1:])
    prefix=np.concatenate((np.zeros_like(jumps[:1]),jumps.cumsum(axis=0)))
    j=np.clip(np.searchsorted(knots,s,side='right')-1,0,len(knots)-2);x=s/L
    g=np.array([a['X'] for a in model.A])[None]+prefix[j]+integrate(knots[j],s)
    T,U=frame(x);F=spline(f.T,0,x);Fs=spline(f.T,1,x);Fss=spline(f.T,2,x)
    Z=spline(z,0,x);Zs=spline(z,1,x);Zss=spline(z,2,x)
    geo=[g,T,F[:,:,None]*U]
    fn=F[:,::-1];fns=Fs[:,::-1];fnss=Fss[:,::-1]
    A=-p*p1;As=-p1*p1-p*p2;Ass=-3*p1*p2-p*p3
    B=-(p*Z)[:,None]*fn
    Bs=-(p1*Z+p*Zs)[:,None]*fn-(p*Z)[:,None]*fns
    Bss=-(p2*Z+2*p1*Zs+p*Zss)[:,None]*fn-2*(p1*Z+p*Zs)[:,None]*fns-(p*Z)[:,None]*fnss
    Bjet=[A[:,None,None]*T+B[...,None]*U,
          (As[:,None]-B*F)[...,None]*T+(Bs+A[:,None]*F)[...,None]*U,
          (Ass[:,None]-2*Bs*F-B*Fs-A[:,None]*F*F)[...,None]*T+
          (Bss+2*As[:,None]*F+A[:,None]*Fs-B*F*F)[...,None]*U]
    # X,Y use cosine modes 1,3,5 in their own mirror chart. Z uses 0,2,4,6.
    odd=np.array([1.,3.,5.]);even=np.array([0.,2.,4.,6.])
    a0=np.stack((np.ones(3),-odd**2,-odd*np.sin(odd*np.pi/2)))
    a1=np.stack((np.ones(4),np.cos(even*np.pi/2),-even**2,-even**2*np.cos(even*np.pi/2)))
    result=np.zeros((3,len(s),7,3),complex);sex=[a['angular_sign'] for a in model.A]
    for j,(G,V,P) in enumerate(zip(geo,Bjet,(p,p1,p2),strict=True)):
        for axis,dirn in ((0,sex[1]),(1,-sex[0])):
            rhs=np.stack((G[:,axis,0],V[:,axis,0],dirn*P))
            c=np.linalg.solve(a0,rhs).T
            factor=np.ones(3) if axis==0 else np.exp(-1j*odd*np.pi/2)
            result[j,:,odd.astype(int),axis]=np.swapaxes(c*factor,0,1)
        rhs=np.stack((G[:,0,1],G[:,1,1],V[:,0,1],V[:,1,1]))
        result[j,:,even.astype(int),2]=np.linalg.solve(a1,rhs)
    return result,dict(end_displacement=g[-1].tolist(),end_tangent=T[-1].tolist())


class Bridge:
    def __init__(self,model,w,cert,u,left,right,op):
        self.L=float(w[-2]);self.cut=op['seam_length'];self.modes=np.arange(len(u)//2+1)
        if 2*self.cut>=self.L:raise ValueError('The two radial contact intervals overlap')
        xx=np.unique(np.r_[np.linspace(0,1,op['radial_stations']),model.s.x])*self.L
        c,self.ports=polar_series(xx,self.L,model,w,cert,op['arc_order'])
        c2,_=polar_series(xx,self.L,model,w,cert,op['arc_order']+8)
        self.arc_error=float(abs(c-c2).max())
        c=np.pad(c,((0,0),(0,0),(0,len(self.modes)-7),(0,0)));self.P=hermite_piece(xx,c)
        self.rims=[];self.fft_errors=[]
        for s,J in ((0.,left),(self.L,right)):
            actual,err=unique_rims(J,u,True);self.fft_errors.append(err)
            self.rims.append(np.stack(actual)-np.stack([self.P(s,nu=i) for i in range(3)]))
        # Compact radial Hermite fields restore the complete primary traces at every angle.
        # They leave the two-axis model unchanged on the middle open band.
        self.hs=BPoly.from_derivatives([0,self.cut],[np.eye(3),np.zeros((3,3))],extrapolate=False)
        self.knots=xx
    def coeff(self,s):
        s=np.asarray(s);co=np.stack([self.P(s,nu=i) for i in range(3)])
        for k in range(2):
            d=s if k==0 else self.L-s;ix=(d>=0)&(d<=self.cut)
            if not np.any(ix):continue
            sign=np.ones(3) if k==0 else np.array([1.,-1.,1.])
            for i in range(3):
                H=self.hs(d[ix],nu=i)*sign[None,:]*sign[i]
                co[i,ix]+=np.einsum('ti,imu->tmu',H,self.rims[k])
        return co
    def jets(self,s,u):
        c=self.coeff(s);eu=np.exp(1j*np.outer(u,self.modes))
        return np.stack([np.einsum('um,tmk->tuk',eu*(1j*self.modes)**b,c[a],optimize=True).real
                         for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
