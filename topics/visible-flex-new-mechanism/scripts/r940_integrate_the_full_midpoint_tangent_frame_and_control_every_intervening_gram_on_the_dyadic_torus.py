"""Integrate midpoint metric corrections on a periodic dyadic world spline."""
import numpy as np
import spline


def spd_power(G,p):
    e,V=np.linalg.eigh(G)
    if np.any(e<=0):raise ArithmeticError('singular physical tangent frame')
    return (V*e[:,None,:]**p)@V.swapaxes(1,2)


def integrate(target,shape,frequency):
    """Minimum unweighted periodic differential residual, with an optional spectral low-pass."""
    n,m=shape;t=target.reshape(n,m,2,3)
    k=2*np.pi*np.fft.fftfreq(n,1/n)[:,None];l=2*np.pi*np.fft.fftfreq(m,1/m)[None]
    w=k*k+l*l;den=w.copy();den[0,0]=1.
    if frequency:den*=1+w/(2*np.pi*frequency)**2
    a=np.fft.fft2(t,axes=(0,1));c=-1j*(k[...,None]*a[:,:,0]+l[...,None]*a[:,:,1])/den[...,None]
    c[0,0]=0.;return spline.filter_sites(np.fft.ifft2(c,axes=(0,1)).real)


def correct(left,right,basis,L,shape,refine=3,frequency=18.,weight=0.):
    """The returned array consists of genuine world coefficients. Its endpoints vanish in time."""
    GL=L@L.swapaxes(1,2);M=.5*(left+right);D=right-left
    target=(1-weight)*(M@M.swapaxes(1,2)+.25*D@D.swapaxes(1,2))+weight*GL
    target_root=spd_power(target,.5)
    # The nearest frame in the whitened target inner product is the row polar factor.
    Ti=np.linalg.inv(target_root);step=np.zeros((*shape,3))
    checks=[]
    for i in range(refine):
        actual=basis.jets(step)[:,1:3]
        T=Ti@(M+.25*actual)
        unit=spd_power(T@T.swapaxes(1,2),-.5)@T
        desired=4*(target_root@unit-M)
        inc=integrate(desired-actual,shape,frequency)
        v=basis.jets(inc)[:,1:3];E=np.linalg.solve(L,desired-actual)
        measure=np.linalg.solve(L,v)
        den=np.sum(measure*measure);gain=np.clip(np.sum(measure*E)/max(1.e-30,den),0.,1.5)
        step+=gain*inc
        error=E-gain*measure
        checks.append([float(gain),float(np.max(np.linalg.norm(error,axis=(1,2)))),float(np.sqrt(np.mean(error**2)))])
    return step,checks


def trace_residual(left,right,V,t):
    """Exact algebraic cross-check of the new three Gram components, in any one frame."""
    q=t*(1-t);U=right-left;M=.5*(left+right);T=(1-t)*left+t*right+q*V
    e=(T@T.swapaxes(-2,-1)-(1-t)*(left@left.swapaxes(-2,-1))-t*(right@right.swapaxes(-2,-1)))
    own=lambda A,B:A@B.swapaxes(-2,-1)
    mid=own(M+.25*V,M+.25*V)-own(M,M)-.25*own(U,U)
    b=q*(4*mid+(t-.5)*(own(U,V)+own(V,U))-(t-.5)**2*own(V,V))
    return float(abs(e-b).max())
