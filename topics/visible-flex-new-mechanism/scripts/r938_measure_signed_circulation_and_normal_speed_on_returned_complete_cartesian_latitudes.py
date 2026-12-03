"""Read relative length, signed circulation and normal-speed spread on complete physical rings."""
import numpy as np

import r938_compute_one_positive_angular_clock_from_two_spectral_cones_on_the_same_cartesian_rings as ac


def signed_rectangles(g,J,a,b,angular_stride,time_stride):
    indices=np.flatnonzero((g.t>=a)&(g.t<=b))
    idx=indices[::time_stride]
    if len(indices) and indices[-1] not in idx:idx=np.r_[idx,indices[-1]]
    angles=np.arange(0,len(g.u),angular_stride)
    if len(idx)<2 or len(angles)<4:return None
    h,q,S=ac.components(J[:,idx][:,:,angles])
    t=g.t[idx];u=g.u[angles]
    delta=np.diff(np.r_[u,u[0]+2*np.pi])
    if np.min(delta)<=0:raise ValueError('Source angles must be ordered around a full turn')
    H=h*g.clock[2][idx][:,angles]
    P=(.5*(H+np.roll(H,-1,axis=1)))@delta/(2*np.pi)
    H=H/P[:,None];K=(q+h*g.clock[1][idx][:,angles])/P[:,None];A=S/P[:,None]
    def time_primitive(F):
        return np.r_[np.zeros_like(F[:1]),np.cumsum(.5*np.diff(t)[:,None]*(F[1:]+F[:-1]),axis=0)]
    U=np.c_[np.zeros(len(t)),np.cumsum(.5*delta*(H+np.roll(H,-1,axis=1)),axis=1)]
    V=time_primitive(K);B=time_primitive(abs(K)+A)
    ring_ratio=S.max(axis=1)/S.min(axis=1)
    eps=(ring_ratio**2-1)/(ring_ratio**2+1)
    ind=int(np.argmax(eps));normal=dict(value=float(eps[ind]),t=float(t[ind]),low=float(S[ind].min()),high=float(S[ind].max()))
    # All azimuths in the chosen subset, with both complementary increasing arcs.
    all_i=np.unique(np.linspace(0,len(angles)-1,min(24,len(angles)),dtype=int))
    ij=np.array([(i,j) for i in all_i for j in all_i if i!=j])
    i,j=ij.T
    arcs=U[:,j]-U[:,i]+2*np.pi*(j<i)
    best=(0.,None)
    for x in range(len(t)-1):
        v=V[x+1:]-V[x];bc=B[x+1:]-B[x]
        circ=arcs[x]-arcs[x+1:]+v[:,j]-v[:,i]
        den=arcs[x]+arcs[x+1:]+bc[:,j]+bc[:,i]
        ratio=abs(circ)/den
        m,n=np.unravel_index(np.argmax(ratio),ratio.shape)
        if ratio[m,n]>best[0]:
            y=x+1+m;l=i[n];r=j[n];qq=1.+ratio[m,n]
            best=float(ratio[m,n]),dict(t=[float(t[x]),float(t[y])],source_angles=[float(u[l]),float(u[r])],
                positive_wrap=bool(r<l),circulation=float(circ[m,n]),weighted_length=float(den[m,n]),
                candidate_epsilon=float((qq*qq-1)/(qq*qq+1)))
    return dict(physical_rings=len(t),angles=len(u),tested_rectangles=len(ij)*len(t)*(len(t)-1)//2,
        transverse_necessary_value=normal,quadrature_witness=best[1],worst_ratio=best[0])
