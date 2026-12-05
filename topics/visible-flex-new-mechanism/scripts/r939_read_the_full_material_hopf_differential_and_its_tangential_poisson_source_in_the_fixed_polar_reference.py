"""Read the actual two-jet Hopf equation in reference conformal coordinates.

The six material rows are X, X_q, X_u, X_qq, X_qu, X_uu. Clock.first
returns the physical radius, lapse and the two logarithmic derivatives.
Optional columns vary the Cartesian jets while holding material labels fixed.
"""
import numpy as np


def data(W,q,clock,columns=None):
    P,L,logP,logL=clock.first(q)
    alpha=P/L
    beta=alpha*alpha*(logP-logL)
    X_t=alpha[:,None]*W[1]
    X_u=W[2]
    lap=alpha[:,None]**2*W[3]+beta[:,None]*W[1]+W[5]
    V=X_t-1j*X_u
    hopf=np.sum(V*V,axis=1)
    source=np.sum(V*lap,axis=1)
    trace=np.sum(X_t*X_t+X_u*X_u,axis=1)
    relative=np.column_stack((trace-abs(hopf),trace+abs(hopf)))/(2*P[:,None]**2)
    state=dict(hopf=hopf,tangential_source=source,trace=trace,relative_eigenvalues=relative,
               target_radius=P,area_density=np.linalg.norm(np.cross(X_t,X_u),axis=1))
    if columns is None:return state
    d_t=alpha[:,None,None]*columns[1];d_u=columns[2];dV=d_t-1j*d_u
    d_lap=alpha[:,None,None]**2*columns[3]+beta[:,None,None]*columns[1]+columns[5]
    state['hopf_columns']=2*np.einsum('ic,icj->ij',V,dV)
    state['source_columns']=np.einsum('ic,icj->ij',V,d_lap)+np.einsum('ic,icj->ij',lap,dV)
    state['trace_columns']=2*(np.einsum('ic,icj->ij',X_t,d_t)+np.einsum('ic,icj->ij',X_u,d_u))
    return state


def summary(state):
    p=state['target_radius'];F=state['hopf'];D=state['tangential_source'];tr=state['trace']
    return dict(maximum_traceless_stretch=float(np.max(abs(F)/(2*p*p))),
                maximum_scalar_stretch=float(np.max(abs(tr/(2*p*p)-1))),
                maximum_tangential_source=float(np.max(abs(D))),
                rms_tangential_source=float(np.sqrt(np.mean(abs(D)**2))),
                maximum_area_error=float(np.max(abs(state['area_density']/(p*p)-1))),
                actual_gram=float(np.max(abs(state['relative_eigenvalues']-1))))
