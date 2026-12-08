"""Positive Fourier kernels on the entire unit flat torus, with a free
density at each target point and all shape/translation derivatives. Two
periodic adjoint equations per physical phase suffice at every bandwidth."""
import numpy as np
from scipy.special import logsumexp
import r940_differentiate_all_marked_harmonic_torus_area_moments_with_two_periodic_poisson_solutions_on_the_actual_closed_shape as adj

class HeatImage:
    def __init__(self,period,translation,order,side,uniform_floor=.002):
        self.period=period
        self.side=side
        self.indices=np.arange(-order,order+1)
        self.grididx=np.ix_(self.indices%side,self.indices%side)
        if side<=2*order:raise ValueError('Fourier layout aliases positive-kernel frequencies')
        self.k=2*np.pi*self.indices
        f=1-np.abs(self.indices)/(order+1)
        self.weight=(1-uniform_floor)*np.outer(f,f)
        self.weight[order,order]+=uniform_floor
        u=period.U.reshape(-1,2)+translation
        self.mu=period.density.ravel()/period.density.sum()
        self.ex=np.exp(-1j*u[:,0,None]*self.k)
        self.ey=np.exp(-1j*u[:,1,None]*self.k)
        moment=self.ex.T@(self.mu[:,None]*self.ey)
        coeff=np.zeros((side,side),complex)
        coeff[self.grididx]=moment*self.weight
        self.rho=(np.fft.ifft2(coeff)*side**2).real
        if self.rho.min()<uniform_floor-1e-11:raise ArithmeticError('positive Fejer convolution failed')
        if abs(self.rho.mean()-1)>5e-11:raise ArithmeticError('total normalized mass changed')

    def adjoint(self,drho):
        a=self.period;nx,ny=a.shape
        coeff=(np.fft.ifft2(drho)*self.side**2)[self.grididx]*self.weight
        def term(c):
            return np.sum((self.ex@c)*self.ey,axis=1).real
        v=term(coeff)
        g=np.stack((term(coeff*(-1j*self.k[:,None])),term(coeff*(-1j*self.k[None,:]))),axis=1)
        deriv_shift=np.sum(self.mu[:,None]*g,axis=0)
        rr=(self.mu[:,None]*g).reshape(nx,ny,2)
        w=np.stack([adj.gradient(a.solve(rr[:,:,i]),a.k,a.l) for i in range(2)],axis=-1)
        # The Poisson operator uses a uniform mean convention. rr contains
        # the 1/(nx*ny) quadrature normalization already.
        q=w@a.D.swapaxes(-1,-2)
        A=-(q+q.swapaxes(-1,-2))/2
        zero=(v-v@self.mu).reshape(nx,ny)/a.density.sum()
        trace=a.density*zero+np.sum(A*a.C,axis=(-2,-1))
        S=.5*trace[...,None,None]*a.inverse-a.density[...,None,None]*(a.inverse@A@a.inverse)
        return 2*S@a.T,deriv_shift

def objective(periods,shifts,order=12,side=40,gamma=32.,eta=24.,loads=False):
    images=[HeatImage(p,d,order,side) for p,d in zip(periods,shifts)]
    mass=np.array([p.rho for p in images]);v=np.log(mass);nt=len(periods)
    a=logsumexp(gamma*v,axis=0);b=logsumexp(-gamma*v,axis=0)
    span=(a+b-2*np.log(nt))/gamma
    q=logsumexp(eta*span);loss=(q-np.log(span.size))/eta
    out=dict(value=float(loss),peak_true_mesh_log_range=float(np.ptp(v,axis=0).max()),
             minimum_smoothed_density=float(mass.min()),maximum_smoothed_density=float(mass.max()),
             target_side=side,bandwidth=order,phases=nt)
    if not loads:return out
    soft=np.exp(eta*span-q)
    rows=soft[None]*(np.exp(gamma*v-a[None])-np.exp(-gamma*v-b[None]))/mass
    shape=[];trans=[]
    for j,p in enumerate(images):
        s,b=p.adjoint(rows[j]);shape.append(s);trans.append(b)
    return out,np.asarray(shape),np.asarray(trans)
