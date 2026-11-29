"""R807. Two complete exact meridional residuals for a finite spatial latitude.

The first chart accepts a symmetric half-integer R799 spinor with no persistent
nontrivial common angular factor. The second explicitly takes the factor, the
primitive generator and the unit integer. Both use the same real W and z as
the actual material position. No disk, Actions or archived-object reads here.
"""
import operator

import numpy as np


def vector_spinor(p, q):
    return np.stack((p*p-q*q, -1j*(p*p+q*q), -2*p*q), axis=-1)


def delta_vector_spinor(p, q, dp, dq):
    return np.stack((2*(p*dp-q*dq), -2j*(p*dp+q*dq), -2*(p*dq+dp*q)), axis=-1)


def ring_state(r, E, W, z, J, V, angular_generator):
    """B is J times the unit complex polar frame, all rows on the same lattice."""
    r=np.asarray(r,float)[:,None]
    m=np.sqrt(np.asarray(E,float))[:,None]
    if np.any(r<=0) or np.any(m<=0) or np.any(J<=0):
        raise ValueError('Invalid actual metric or angular speed.')
    B=angular_generator
    D=J[...,None]*W-(r*z)[...,None]*V
    M=np.mean(np.sum(D*B,axis=-1),axis=1)
    if np.any(~np.isfinite(M)) or np.any(abs(M)==0):
        raise ArithmeticError('Vanishing meridian phase moment for this chart.')
    phase=M/abs(M)
    frame=phase.conj()[:,None,None]*B
    residual=D-m[...,None]*frame.real
    return dict(M=M,phase=phase,D=D,B=B,frame=frame,r=r,m=m,J=J,V=V,W=W,z=z,
                full_meridian_vector=residual,
                full_Fourier=np.fft.rfft(residual,axis=1)/J.shape[1],
                objective=np.mean(np.sum(residual**2,axis=-1),axis=1),
                moment_lower=abs(M),
                moment_as_on_root=m[:,0]*np.mean(J*J,axis=1),
                unit_circle_defects=np.stack((np.max(abs(np.sum(B*V,axis=-1)),axis=1),
                    np.max(abs(np.sum(B*B,axis=-1)),axis=1),
                    np.max(abs(np.sum(B*B.conj(),axis=-1)-2*J*J),axis=1)),axis=1))


def principal(r,E,W,z,p,q,degree):
    """The unmodified centred raw half-integer spinor with the standard paired cap winding."""
    n=p.shape[1]
    if n%2==0 or n<4*degree+1 or p.shape!=q.shape:
        raise ValueError('Complete angular products require an odd unaliased grid.')
    product=p*q.conj()
    J=abs(p)**2+abs(q)**2
    V=np.stack((2*product.real,2*product.imag,abs(p)**2-abs(q)**2),axis=-1)
    out=ring_state(r,E,W,z,J,V,vector_spinor(p,q))
    coeff=np.fft.rfft(J,axis=1)/n
    out['density_above_exact_principal_degree']=coeff[:,(degree-1)//2+1:degree+1]
    return out


def primitive_chart(r,E,W,z,A,u1,u2,k,raw_degree,primitive_degree,factor_width):
    """t=A u is the actual same spinor times the fixed carrier; k is an integer in the primitive pair.

    u has ordinary frequencies 0..primitive_degree and no common complex root.
    A has an arbitrary common integer carrier and its squared modulus has degree
    at most factor_width. Non-coprime submitted generators remain a sufficient
    chart if the vector vanishes, but do not prove completeness of the chart.
    """
    n=A.shape[1]
    if isinstance(k, (bool, np.bool_)):
        raise ValueError('The primitive Wronskian index must be an integer.')
    try:
        k=operator.index(k)
    except TypeError as exc:
        raise ValueError('The primitive Wronskian index must be an integer.') from exc
    if not 1<=k<=2*primitive_degree-1:
        raise ValueError('A true nonflat radial solution requires an admissible Wronskian index.')
    bdeg=factor_width+max(k,abs(2*primitive_degree-k))
    ddeg=2*raw_degree
    required=max(2*max(ddeg,bdeg),ddeg+bdeg,2*bdeg)+1
    if n%2==0 or n<required or A.shape!=u1.shape or u1.shape!=u2.shape:
        raise ValueError('Incomplete general meridional Fourier lattice.')
    psi=2*np.pi*np.arange(n)/n
    mass=abs(A)**2
    J=mass*(abs(u1)**2+abs(u2)**2)
    v=u1*u2.conj()
    V=mass[...,None]*np.stack((2*v.real,2*v.imag,abs(u1)**2-abs(u2)**2),axis=-1)
    # Bχ = Re(e^{-iχ}B); (ju)u* carries e^{+ikψ}.
    B=(mass*np.exp(-1j*k*psi))[...,None]*vector_spinor(u1,u2)
    return ring_state(r,E,W,z,J,V,B)


def differential(st,dW,dz,dJ,dV,dB,dE=None):
    """One complete real control direction, including the best meridional phase."""
    J,V,W,z,m,r=tuple(st[k] for k in ('J','V','W','z','m','r'))
    D,B,M=st['D'],st['B'],st['M']
    dD=dJ[...,None]*W+J[...,None]*dW-(r*dz)[...,None]*V-(r*z)[...,None]*dV
    dM=np.mean(np.sum(dD*B+D*dB,axis=-1),axis=1)
    angular_rate=np.imag(dM/M)
    dframe=st['phase'].conj()[:,None,None]*dB-1j*angular_rate[:,None,None]*st['frame']
    out=dD-m[...,None]*dframe.real
    if dE is not None:
        out-=np.asarray(dE)[:,None,None]/(2*m[...,None])*st['frame'].real
    return dict(dM=dM,phase_angle_direction=angular_rate,all_vector_direction=out,
                all_Fourier_direction=np.fft.rfft(out,axis=1)/J.shape[1])


def exact_angular_rows(spin,spin_psi,J,E,phase):
    """Nontrivial whole-circle compatibility; numerical observations remain finite."""
    p,q=spin;pr,qr=spin_psi
    L=p*qr-q*pr
    m=np.sqrt(E)[:,None]
    y=2*m*(phase.conj()[:,None]*L).real+J*J
    return y,np.fft.rfft(y,axis=1)/J.shape[1]
