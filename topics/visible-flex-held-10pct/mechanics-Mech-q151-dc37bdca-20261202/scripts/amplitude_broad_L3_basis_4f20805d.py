"""Overlap the accepted free L2 meridian basis with seven broad C2 splines on each signed shoulder."""
from copy import copy
import numpy as np
from scipy.interpolate import BSpline
import amplitude_local_meridian_basis_4f20805d as mer
from amplitude_radial_equilibrium_4f20805d import digest


def build(old,targets):
    source=np.asarray(old._geom.data['knots'])
    edges=source[[int(np.argmin(abs(source-q))) for q in targets]]
    mer.require(len(edges)==11 and np.all(np.diff(edges)>0) and np.max(abs(edges-targets))<.004 and
        edges[0]<old.local_edges[-1]<edges[3] and edges[-1]<source[-1],
        'Broad shoulder support does not overlap the archived L2 patch')
    plus=[BSpline.basis_element(edges[i:i+5],extrapolate=False) for i in range(7)]
    minus=-edges[::-1]
    functions=plus+[BSpline.basis_element(minus[i:i+5],extrapolate=False) for i in range(7)]
    model=copy(old)
    model.parent=old
    model.local_functions=functions
    model.local_edges=np.unique(np.r_[old.local_edges,edges,minus]).tolist()
    model.basis=mer.augmented_basis(old.basis,old.grid,functions)
    model.size=model.basis.size+len(model.basis.extra)
    model.s=copy(old.s)
    model.s.basis,model.s.size=model.basis,model.size+2
    model.s.xrest=np.zeros(model.s.size)
    model.s._last=model._reference=None
    model.gauge=model.pose_rows(model.registration_weights,model.grid.yr[0])
    u=model.grid.u
    er=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    rows=[]
    for trig in (np.cos,np.sin):
        f=np.zeros_like(model.grid.y0[0])
        f[model.rings]=er*(2*trig(2*u)/(len(model.rings)*len(u)))[:,None]
        rows.append(model.position_adjoint(f))
    model.observables=np.asarray(rows)
    n=old.basis.shape[1]
    model.parent_indices=np.r_[np.arange(model.basis.size).reshape(model.basis.shape)[:,:n,:].ravel(),
                               np.arange(model.basis.size,model.size)]
    mer.require(old.size==2985 and model.size==3447 and n==90 and
        all(np.array_equal(a,b[:,:,:n]) for a,b in zip(old.basis.B,model.basis.B,strict=True)) and
        np.allclose(old.gauge,model.gauge[:,model.parent_indices],atol=2e-13,rtol=2e-12) and
        np.allclose(old.observables,model.observables[:,model.parent_indices],atol=2e-13,rtol=2e-12),
        'An old physical basis direction or material control changed')
    # Scalar meridian splines must be independent on the actual material lines outside the old support.
    # The physical natural Hessian still independently checks all 462 added Cartesian directions.
    work=[]
    for left,right in zip(edges[:-1],edges[1:]):
        if right>old.local_edges[-1]:
            work.extend(left+f*(right-left) for f in (.127,.339,.633,.849) if left+f*(right-left)>old.local_edges[-1])
    test=np.zeros((len(work),len(plus)))
    for i,fun in enumerate(plus):
        points=np.asarray(work)
        keep=(points>=fun.t[fun.k])&(points<=fun.t[-1-fun.k])
        test[keep,i]=fun(points[keep])
    sv=np.linalg.svd(test,compute_uv=False)
    mer.require(sv[-1]>1e-10*sv[0],'Broad scalar directions are not individually resolved outside the old support')
    return model,dict(retained_meridional_columns=n,retained_physical_coordinates=old.size,
        added_meridional_columns=len(functions),added_physical_coordinates=model.size-old.size,
        new_dimension=model.size,source_knot_indices=np.searchsorted(source,edges).tolist(),positive_actual_knots=edges.tolist(),
        physical_parent_index_sha256=digest(model.parent_indices),first_support_q=float(edges[0]),last_support_q=float(edges[-1]),
        independent_outer_scalar_singular_range=[float(sv[-1]),float(sv[0])],original_L2_edge_q=float(old.local_edges[-1]),
        old_and_new_material_ring_q=model.grid.q[model.rings].tolist(),no_fixed_shoulder_latitudes=True)


def audit_new_jets(model):
    n=model.parent.basis.shape[1]
    measured=np.zeros((6,len(model.local_functions)))
    scales=np.zeros_like(measured)
    def audit(basis,g):
        shoulder=g.dq<0
        signed=np.where(shoulder,g.side*g.q,np.sign(g.side)*3.)
        expected=[]
        for f in model.local_functions:
            t=f.t[f.k:-f.k]
            valid=(signed>t[0])&(signed<t[-1])
            z=signed[valid]
            arrays=np.zeros((3,len(signed)))
            for j,node in enumerate(t):
                denominator=np.prod(node-np.delete(t,j))
                r=np.maximum(node-z,0.)
                for d,c in enumerate((1.,-3.,6.)):
                    arrays[d,valid]+=(t[-1]-t[0])*c*r**(3-d)/denominator
            arrays[1]*=g.side
            expected.append(arrays)
        want=np.stack(expected,axis=-1)
        for i,(d,ang) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
            actual=basis.B[d][:,:,n:]
            ref=want[d][:,None,:]
            angular_peak=np.max(abs(basis.H[ang]),axis=0)[None,:,None]
            measured[i]=np.maximum(measured[i],np.max(abs(actual-ref)*angular_peak,axis=(0,1)))
            scales[i]=np.maximum(scales[i],np.max(abs(ref)*angular_peak,axis=(0,1)))
    audit(model.basis,model.grid)
    for side in (1,-1):
        edges=np.asarray(model.local_edges)
        pos=edges[edges>=0]
        q=np.unique(np.r_[0.,model.grid.q[model.rings],pos,(pos[:-1]+pos[1:])*.5,
                            pos[:-1]*.771+pos[1:]*.229,pos[:-1]*.211+pos[1:]*.789])
        u=np.array([.019,.173,.741,1.39,1.91,2.71,3.22,4.78,5.69])
        for ch,qs in (('shoulder',q),('cap',np.array([.0017,.023,.143,.27]))):
            view=model.sample(ch,qs,u,side)
            audit(view.basis,view.grid)
    rel=measured/np.maximum(1.,scales)
    mer.require(np.max(rel)<=1e-7,'Broad physical displacement jets differ from the divided-difference cubic')
    return dict(all_new_meridional_columns=len(model.local_functions),all_cartesian_directions=462,
                source_native_and_independent_charts=True,method='Independent divided-difference cubic and both derivatives on the original material chart; all retained Fourier factors.',
                maximum_absolute_by_jet=measured.max(axis=1).tolist(),maximum_scaled_by_jet=rel.max(axis=1).tolist(),
                tolerance=1e-7,passed=True)
