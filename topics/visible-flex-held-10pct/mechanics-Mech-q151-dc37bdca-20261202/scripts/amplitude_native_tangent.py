"""Stream original-span Koiter Hessians at saved free-shell states, mm/N units."""
from types import SimpleNamespace

import numpy as np
from scipy import sparse

from amplitude_free_spline import FreeShell
from koiter import contraction
from phase_mechanics import quadrature


def _block_reference(natural, weights, model):
    p,u,r,s,t = natural[:,1:].transpose(1,0,2)
    cr = np.cross(p,u)
    jac = np.linalg.norm(cr,axis=1)
    normal = cr/jac[:,None]
    dot = lambda a,b: np.einsum('ni,ni->n',a,b)
    a0 = np.stack((dot(p,p),dot(u,u),dot(p,u)),axis=1)
    b0 = np.stack((dot(normal,r),dot(normal,t),dot(normal,s)),axis=1)
    metric = np.empty((len(p),2,2))
    metric[:,0,0],metric[:,1,1] = a0[:,0],a0[:,1]
    metric[:,0,1] = metric[:,1,0] = a0[:,2]
    return SimpleNamespace(a0=a0,b0=b0,w=weights*jac,K=contraction(metric,.38),
                           cm=model.cm,cb=model.cb)


def block_hessians(model, states, natural, mats, weights):
    """Assemble a bounded batch. All states share the reference and jet map."""
    natural = natural.reshape(-1,6,3)
    count = len(natural)
    ref = _block_reference(natural,np.asarray(weights).ravel(),model)
    reorder = np.arange(15*count).reshape(5,count,3).transpose(1,0,2).ravel()
    design = sparse.vstack(mats[1:],format='csr')[reorder]
    transposed = design.T
    ids,ptr = np.arange(count),np.arange(count+1)
    for x in states:
        y = (natural[:,1:]+(design@x).reshape(-1,5,3)).astype(complex)
        hp = np.empty((count,15,15))
        # Keep the complete stress-dependent geometric tangent, including the
        # current normal and its derivative. This is the audited nodal kernel.
        for k in range(15):
            y[:,k//3,k%3] += 1e-25j
            force = FreeShell._point(ref,y)[1]
            hp[:,:,k] = force.imag.reshape(-1,15)/1e-25
            y[:,k//3,k%3] -= 1e-25j
        hp = (hp+hp.transpose(0,2,1))*.5
        diagonal = sparse.bsr_matrix((hp,ids,ptr),shape=(15*count,15*count))
        yield (transposed@(diagonal@design)).tocsc()


def native_hessian_many(model, states, cache=None, order=4, n_angle=256, quadrature_config=None):
    """Return one symmetric CSC tangent per input field, in model coordinates.

    The natural-area domain, source spans and uniform angular weights agree
    with the independent readback. Zero-weight extrema search points contribute
    no Hessian. Only the current radial batch has an allocated jet matrix.
    """
    states = [np.asarray(x,dtype=float) for x in states]
    if any(x.shape!=(model.n,) for x in states):
        raise ValueError('Every state must match the current model coefficient space')
    if order<1 or n_angle<4:
        raise ValueError('Invalid quadrature resolution')
    if not states:
        return []
    results = [sparse.csc_matrix((model.n,model.n)) for _ in states]
    geo = model.geometry
    if quadrature_config is None:
        u_old = 2*np.pi*np.arange(n_angle)/n_angle
        wu_old = np.full(n_angle,2*np.pi/n_angle)
        def integration(chart,side):
            qs,ws = quadrature(geo,chart,order)
            return qs,ws,u_old,wu_old
    else:
        from amplitude_native_quadrature import NativeQuadrature
        integration = NativeQuadrature(geo,order,n_angle,quadrature_config).integration
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            qs,ws,u,wu = integration(chart,side)
            rows = max(1,2048//len(u))
            for lo in range(0,len(qs),rows):
                q,w = qs[lo:lo+rows],ws[lo:lo+rows]
                natural,mats = model.evaluation_design(chart,side,q,u)
                weights = np.outer(w,wu).ravel()
                for i,block in enumerate(block_hessians(model,states,natural,mats,weights)):
                    results[i] += block
    return [((h+h.T)*.5).tocsc() for h in results]
