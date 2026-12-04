"""Recover a periodic Cartesian latitude from a new physical tangent on the fixed material annulus."""
import numpy as np
from scipy.interpolate import CubicSpline
from r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants import Position


# The first axis holds the value and its first and second physical radial derivatives.
def mul(a,b):
    return np.stack((a[0]*b[0],a[1]*b[0]+a[0]*b[1],
                     a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]))


def power(a,p):
    if np.min(a[0])<=1e-12:raise ValueError('A positive radial jet collapsed')
    v=a[0]**p;d=p*a[0]**(p-1)
    return np.stack((v,d*a[1],d*a[2]+p*(p-1)*a[0]**(p-2)*a[1]**2))


def dot(a,b):
    return np.sum(mul(a,b),axis=-1,keepdims=True)


def unit(a):
    return mul(a,power(dot(a,a),-.5))


def cutoff(x,L,a,b,c,d):
    def step(x,rate):
        x=np.clip(x,0,1)
        return np.array((x**3*(10-15*x+6*x*x),30*x*x*(1-x)**2*rate,
                         60*x*(1-x)*(1-2*x)*rate**2))
    return mul(step((x-a)/(b-a),1/(L*(b-a))),step((d-x)/(d-c),-1/(L*(d-c))))[:,:,None,None]


def pullback(reg,c,metric,x,u):
    L=reg.L
    def label(order,angular):
        k=reg.modes+(2 if angular else 0)
        z=c[reg.n:] if angular else c[:reg.n]
        coeff=z.reshape(reg.s.nr,len(k));amp=1. if angular else L
        def read(i,b):
            arg=k[:,None]*u+b*np.pi/2
            wave=k[:,None]**b*(np.sin(arg) if angular else np.cos(arg))
            return amp*(reg.s.R(x,nu=i)@coeff@wave)/L**i
        i,b=order
        v=np.stack([read(i+h,b) for h in range(3)])
        if not i and not b:
            if angular:v[0]+=u
            else:v[0]+=L*x[:,None];v[1]+=1
        if (i,b)==((0,1) if angular else (1,0)):v[0]+=1
        return v[...,None]
    t=label((0,0),False);tu=label((0,1),False);vu=label((0,1),True)
    tt=label((1,0),False);vt=label((1,0),True)
    def coefficient(poly):
        at=poly(t[0]/L,nu=1)/L;att=poly(t[0]/L,nu=2)/L**2
        return np.stack((poly(t[0]/L),at*t[1],att*t[1]**2+at*t[2]))
    A=coefficient(metric.A);Q=coefficient(metric.Q)
    E=mul(A,mul(tt,tt))+mul(Q,mul(vt,vt));G=mul(A,mul(tu,tu))+mul(Q,mul(vu,vu))
    F=mul(A,mul(tt,tu))+mul(Q,mul(vt,vu))
    return power(G,.5),mul(F,power(mul(E,G),-.5))


class Latitudes:
    def __init__(self,Y,reg,labels,metric,edges,angles,radial_samples,modes):
        self.Y=Y;self.L=float(Y.L);self.keep=modes;self.angles=angles
        if angles%2 or not 0<modes<min(angles//2,len(Y.modes)):raise ValueError('Unresolved tangent frequency')
        x=Y.x;u=2*np.pi*np.arange(angles)/angles
        self.u=u;self.w=cutoff(x,self.L,*edges)
        self.edge_mask=(x<=edges[0])|(x>=edges[-1])
        wave=np.exp(1j*np.outer(Y.modes,u));self.U=np.einsum('xjmd,mu->jxud',Y.nodes,
                (1j*Y.modes[:,None])*wave,optimize=True).real
        self.h=power(dot(self.U,self.U),.5);self.e=unit(self.U)
        # Give the auxiliary meridian direction its own C2 interpolant. Its
        # radial second derivative is never taken across a third-derivative jump in Y.
        xs=np.unique(np.r_[np.linspace(0,1,radial_samples),edges])
        sol=CubicSpline(xs*self.L,Y.field(xs,u)[1],axis=0,bc_type='natural')
        t=np.stack([sol(x*self.L,nu=i) for i in range(3)])
        self.t=unit(t);self.cos=dot(self.e,self.t)
        self.n=unit(self.e-mul(self.cos,self.t))
        self.g,self.target_cos=pullback(reg,labels,metric,x,u)
        self.one=np.zeros_like(self.g);self.one[0]=1
        self.zero=np.zeros_like(self.U)

    def construct(self,amount,shear,dz):
        s=self.w*amount;v=self.h+mul(s,self.g-self.h)
        c=self.cos+mul(self.w*shear,self.target_cos-self.cos)
        if np.max(abs(c[0]))>=1:raise ArithmeticError('The preferred angular frame is singular')
        tang=mul(c,self.t)+mul(power(self.one-mul(c,c),.5),self.n)
        delta=mul(v,tang)-self.U
        delta[:,self.edge_mask]=0
        periods=2*np.pi*np.linalg.norm(np.mean(delta,axis=2),axis=-1)
        if np.max(periods[0])>2e-9 or np.max(periods[1:])>1e-5:raise ArithmeticError('Mirror period failed')
        h=2*np.fft.rfft(delta,axis=2)/self.angles;h[:,:,0]*=.5;h[:,:,-1]*=.5
        h[:,:,0]=0;h[:,:,1:]/=1j*np.arange(1,h.shape[2])[None,None,:,None]
        # Pass only the change through the finite angular basis. All high
        # frequencies of the original two rims and of the source survive.
        hi=self.keep;k=np.arange(hi+1);nodes=self.Y.nodes.copy()
        for coord in range(3):
            kk=k[(k%2)==(0 if coord==2 else 1)]
            v0=h[:,:,:hi+1,coord][:,:,kk].transpose(1,0,2)
            nodes[:,:,kk,coord]+=1j*v0.imag if coord==1 else v0.real
        nodes[:,:,0,2]+=dz*self.w[:,:,0,0].T
        nodes[self.edge_mask]=self.Y.nodes[self.edge_mask]
        P=Position(self.Y.x,self.Y.L,nodes)
        newdu=np.einsum('xjmd,mu->jxud',nodes-self.Y.nodes,
                    1j*self.Y.modes[:,None]*np.exp(1j*np.outer(self.Y.modes,self.u)),optimize=True).real
        err=np.linalg.norm(newdu-delta,axis=-1)
        return P,dict(period_max_by_radial_order=np.max(periods,axis=1).tolist(),
            nodal_angular_tangent_error_by_radial_order=np.max(err,axis=(1,2)).tolist(),
            ideal_target_angular_speed_rms=float(np.sqrt(np.mean((v[0]/self.g[0]-1)**2))),
            omitted_primitive_tail=np.max(np.sum(abs(h[:,:,hi+1:]),axis=2),axis=(1,2)).tolist())
