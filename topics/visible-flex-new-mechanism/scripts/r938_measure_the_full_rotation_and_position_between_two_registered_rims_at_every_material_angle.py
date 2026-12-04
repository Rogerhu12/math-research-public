"""Meridian endpoint tests from a single curvature budget on the entire material band.

The metric callback returns the true parameter values p, p_ss and the two signed
mirror meridian curvatures at the requested physical stations. This file is a
floating-point quadrature operator. Its output compares two full registered rims.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss, legvander, Legendre
from scipy.spatial.transform import Rotation


def gauss_integration(order):
    z,w=leggauss(order)
    vand=legvander(z,order-1);anti=np.empty_like(vand)
    for k in range(order):
        pol=Legendre.basis(k).integ()
        anti[:,k]=(pol(z)-pol(-1.))/2.
    return (z+1.)/2,w/2,np.linalg.solve(vand.T,anti.T).T


def integral(nodes,weights,indefinite,widths):
    arr=np.asarray(nodes)
    if arr.ndim==2:arr=arr[:,:,None]
    mass=np.einsum('j,ijk,i->ik',weights,arr,widths)
    start=np.vstack((np.zeros((1,arr.shape[-1])),np.cumsum(mass,axis=0)[:-1]))
    partial=np.einsum('pj,ijk,i->ipk',indefinite,arr,widths)+start[:,None,:]
    return partial,np.sum(mass,axis=0)


def clock(evaluate,breaks,order,B,use_definite):
    x,w,A=gauss_integration(order);edges=np.asarray(breaks);ds=np.diff(edges)
    if not (order>=2 and B>0. and np.all(ds>0)):raise ValueError('Nonregular meridian quadrature')
    s=edges[:-1,None]+ds[:,None]*x
    p,acc,f0,f1=map(np.asarray,evaluate(s.ravel()))
    p,acc,f0,f1=[a.reshape(s.shape) for a in (p,acc,f0,f1)]
    if np.any(p<=0.):raise ValueError('Nonpositive physical meridian radius')
    K=-acc/p;positive=K>0;inconsistent=positive&(f0*f1<=0);impossible=abs(K)>B*B
    active=positive&~inconsistent&~impossible&bool(use_definite)
    # At inconsistent nodes the general operator remains meaningful by itself.
    h=np.where(active,np.sign(f0)*(B+K/B)/2.,0.);d=np.where(active,(B-K/B)/2.,B)
    psi,totalpsi=integral(h,w,A,ds);q=psi[:,:,0]
    Pp=np.stack((q*0.,np.cos(q),np.sin(q)),axis=-1);pp,PL=integral(Pp,w,A,ds)
    W=float(ds@(d@w));L=edges[-1]-edges[0]
    if W>0.:
        mean=np.einsum('i,j,ij,ijc->c',ds,w,d,pp)/W
        var=float(np.einsum('i,j,ij,ijc,ijc->',ds,w,d,pp-mean,pp-mean)/W)
    else:mean=np.zeros(3);var=0.
    return dict(length=float(L),end_angle=float(totalpsi[0]),P_end=PL,mean=mean,var=var,
                W=W,gauss_nodes=s.size,over_curvature_nodes=int(impossible.sum()),
                unsigned_axis_conflict_nodes=int(inconsistent.sum()),minimum_p=float(p.min()))


def orthoframes(Xs,Xu):
    nt=np.linalg.norm(Xs,axis=1);nu=np.linalg.norm(Xu,axis=1)
    if min(nt.min(),nu.min())<=0.:raise ValueError('A retained rim tangent was zero')
    t=Xs/nt[:,None];e=Xu/nu[:,None];mix=(e*t).sum(axis=1)
    unit=t-mix[:,None]*e;un=np.linalg.norm(unit,axis=1)
    if un.min()<1e-6:raise ValueError('Degenerate rim frame')
    unit/=un[:,None]
    return np.stack((e,unit,np.cross(e,unit)),axis=2),float(np.max(abs(mix)))


def continuous_lift(frames):
    q=Rotation.from_matrix(frames).as_quat()
    for j in range(1,len(q)):
        if q[j-1]@q[j]<0:q[j]*=-1.
    return q,int(np.sign(q[-1]@q[0]))


def compare(reference,first,last,u,endpoint_p,endpoint_v,B):
    u=np.asarray(u);g0,error0=orthoframes(first[1],first[2]);f1,error1=orthoframes(last[1],last[2])
    W=reference['W'];L=reference['length'];P=reference['P_end'];mean=reference['mean'];V=reference['var']
    q=reference['end_angle']
    rx=np.array([[1.,0.,0.],[0.,np.cos(q),-np.sin(q)],[0.,np.sin(q),np.cos(q)]])
    gl=f1@rx.T;delta=last[0]-first[0];A=gl-g0
    C=delta-np.einsum('ijk,k->ij',gl,P)
    if W>0. and V<=0.:raise ValueError('Degenerate computed covariance at positive budget')
    a0,b0=continuous_lift(g0);a1,b1=continuous_lift(gl)
    dot=np.clip(np.einsum('ij,ij->i',a0,a1),-1.,1.)
    du=np.diff(np.r_[u,u[0]+2*np.pi])
    if not np.all(du>0):raise ValueError('One common cyclic material order is required')
    # For every putative thickness-B realization the true angular frame speed
    # at its hard rim is at most hypot(pB,v); a true endpoint lift on this mesh
    # then follows the unique short rotation when the bound times du is <pi.
    turn_bounds=np.hypot(np.asarray(endpoint_p)*B,endpoint_v)*float(max(du))
    full=np.linalg.norm(delta,axis=1)-L
    def peak(x):
        j=int(np.argmax(x));return dict(maximum=float(x[j]),index=j,angle=float(u[j]))
    signs=[peak(2*np.arccos(np.clip(s*dot,-1.,1.))-W) for s in (1.,-1.)]
    corrected=C+np.einsum('ijk,k->ij',A,mean)
    op=np.linalg.svd(np.concatenate((A,corrected[:,:,None]/np.sqrt(V)),axis=2),
                     compute_uv=False)[:,0]-W if W>0. else np.maximum(np.linalg.norm(A,axis=(1,2)),np.linalg.norm(C,axis=1))
    return dict(same_label_chord_excess=peak(full),full_frame_and_displacement_excess=peak(op),
                ordinary_SO3_excess=peak(2*np.arccos(abs(dot))-W),
                signed_common_choice_excess=signs,better_global_sign=int(1 if signs[0]['maximum']<=signs[1]['maximum'] else -1),
                edge_windings=[b0,b1],maximum_registered_rim_angular_turn_bound=turn_bounds.tolist(),
                discrete_lift_valid_for_exact_admissible_rims=bool(max(turn_bounds)<np.pi),
                rim_frame_orthogonalization=[error0,error1],physical_length=L,
                end_displacement_translation_residual=peak(np.linalg.norm(C,axis=1)))
