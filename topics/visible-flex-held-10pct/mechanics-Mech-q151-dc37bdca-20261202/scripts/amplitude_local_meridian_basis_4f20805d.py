"""Compact C2 cubic meridian functions appended to the original free spherical trial space."""
from copy import copy
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cholesky,null_space,solve_triangular

import amplitude_radial_equilibrium_4f20805d as radial
from free_shell_4f20805d import FreeShell
from q151_ritz import HALF,L,R


def require(ok,message):
    if not ok:
        raise ValueError(message)


def signature(B):
    return radial.digest(np.asarray(B,dtype=np.float64))


def augmented_basis(original,grid,functions):
    basis=copy(original)
    # The material distance runs continuously from the lower to upper hemisphere.
    # For shoulder q=0 at the equator; cap distances use the original chart derivatives.
    s=grid.side*(HALF-grid.d)
    sq=-grid.side*grid.dq
    sqq=-grid.side*grid.dqq
    b=np.zeros((3,len(s),len(functions)))
    for k,f in enumerate(functions):
        inside=(s>=f.t[0+f.k])&(s<=f.t[-1-f.k])
        if not np.any(inside):
            continue
        z=s[inside]
        b[0,inside,k]=f(z)
        ds=f.derivative(1)(z)
        b[1,inside,k]=ds*sq[inside]
        b[2,inside,k]=f.derivative(2)(z)*sq[inside]**2+ds*sqq[inside]
    parity=original.shape[0]
    basis.B=[np.concatenate((v,np.broadcast_to(new[:,None,:],(len(s),parity,len(functions)))),axis=2)
             for v,new in zip(original.B,b)]
    basis.shape=(parity,original.shape[1]+len(functions),3)
    basis.size=int(np.prod(basis.shape))
    basis.extra=list(original.extra)
    return basis


class LocalShell(FreeShell):
    def sample(self,chart,q,u,side):
        view=self.parent.sample(chart,q,u,side)
        view.basis=augmented_basis(view.basis,view.grid,self.local_functions)
        view.size=self.size
        return view

    def whitener(self,gauge=None):
        require(self._reference is not None and gauge is not None,
                'The full source G3 natural metric is required for new local displacement directions')
        Q=null_space(gauge/np.linalg.norm(gauge,axis=1)[:,None])
        red=Q.T@self._reference@Q
        red=(red+red.T)/2
        diag=np.diag(red)
        require(np.isfinite(diag).all() and np.min(diag)>0,'Invalid local natural energy direction')
        scale=np.sqrt(diag)
        normalized=red/scale[:,None]/scale[None,:]
        factor=cholesky(normalized,lower=True)
        W=solve_triangular(factor,(Q/scale[None,:]).T,lower=True).T
        metric=W.T@self._reference@W
        error=np.linalg.norm(metric-np.eye(len(metric)),ord=np.inf)
        require(np.isfinite(error) and error<1.e-5,'Unresolved conditioning of new displacement directions')
        # Bound for the existing solver's optional reference dual diagnostic.
        self.last_whitened_min=float(max(0.,1-error))
        self.local_reference_audit=dict(coordinates=Q.shape[1],diagonal_range=[float(np.min(diag)),float(np.max(diag))],
            measured_whitening_identity_infinity_norm=float(error),metric='source G3 natural Koiter tangent',
            same_old_48_reference_checked_separately=True,rigid_gauge_rows=gauge.shape[0])
        return W


def build(old,positive_edges):
    source=np.asarray(old._geom.data['knots'])
    chosen=[]
    for x in positive_edges:
        i=int(np.argmin(abs(source-x)))
        require(abs(source[i]-x)<=1e-13,'Local knot is not an original material shoulder-span boundary')
        chosen.append(float(source[i]))
    require(chosen[0]==0 and len(chosen)>=4 and np.all(np.diff(chosen)>0) and chosen[-1]<L,
            'Invalid compact meridian support')
    marks=np.r_[-np.asarray(chosen[:0:-1]),chosen]
    # Every five consecutive distinct knots give one complete, compact cubic B spline.
    functions=[BSpline.basis_element(marks[j:j+5],extrapolate=False) for j in range(len(marks)-4)]
    shell=copy(old)
    shell.__class__=LocalShell
    shell.parent=old
    shell.local_functions=functions
    shell.local_edges=marks.tolist()
    shell.basis=augmented_basis(old.basis,old.grid,functions)
    shell.size=shell.basis.size+len(shell.basis.extra)
    shell.s=copy(old.s)
    shell.s.basis=shell.basis
    shell.s.size=shell.size+2
    shell.s.xrest=np.zeros(shell.s.size)
    shell.s._last=shell._reference=None
    shell.gauge=shell.pose_rows(shell.registration_weights,shell.grid.yr[0])
    u=shell.grid.u
    er=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    rows=[]
    for trig in (np.cos,np.sin):
        force=np.zeros_like(shell.grid.y0[0])
        force[shell.rings]=er*(2*trig(2*u)/(len(u)*len(shell.rings)))[:,None]
        rows.append(shell.position_adjoint(force))
    shell.observables=np.asarray(rows)
    shell.parent_indices=np.r_[np.arange(shell.basis.size).reshape(shell.basis.shape)[:,:old.K,:].ravel(),
                                np.arange(shell.basis.size,shell.size)]
    require(shell.size-old.size==33*len(functions) and
            max(np.max(abs(b[:,:,:old.K]-a)) for a,b in zip(old.basis.B,shell.basis.B))==0 and
            np.allclose(shell.gauge[:,shell.parent_indices],old.gauge,atol=2e-13,rtol=2e-12) and
            np.allclose(shell.observables[:,shell.parent_indices],old.observables,atol=2e-13,rtol=2e-12),
            'An old direction or physical material-control row changed')
    return shell


def embed(shell,x,degree):
    old=shell.parent
    y=np.zeros(shell.size)
    y[shell.parent_indices]=x
    error=np.zeros(6)
    ref=np.ones(6)
    def record(a,b):
        nonlocal error,ref
        error=np.maximum(error,np.max(abs(a-b),axis=(1,2,3)))
        ref=np.maximum(ref,np.max(abs(a),axis=(1,2,3)))
    record(old.jets(x),shell.jets(y))
    rng=np.random.default_rng(9176)
    adj=0.
    for side in (1,-1):
        for chart,extent in (('shoulder',L),('cap',R)):
            q=extent*np.array([.0013,.0137,.231,.773])
            if chart=='shoulder':
                q=np.r_[0.,old.grid.q[old.rings[0]],q,np.asarray(shell.local_edges)[np.asarray(shell.local_edges)>0]]
            u=np.array([.113,.711,2.875,4.23,5.988])
            a,b=old.sample(chart,q,u,side),shell.sample(chart,q,u,side)
            record(a.jets(x),b.jets(y))
            v=rng.normal(size=shell.size)
            applied=b.basis.apply(v)
            f=rng.normal(size=applied.shape)
            lhs=b.jet_adjoint(f)@v
            rhs=np.vdot(f,applied)
            adj=max(adj,float(abs(lhs-rhs)/max(1.,abs(lhs),abs(rhs))))
    o,J=old.projected_equator(np.deg2rad(degree))
    o1,J1=shell.projected_equator(np.deg2rad(degree))
    c1=o1+J1@y
    ring=float(max(abs(o+J@x-c1)))
    gauge=float(max(abs(old.gauge@x-shell.gauge@y)))
    require(max(error/ref)<=1e-9 and ring<=1e-9 and gauge<=1e-8 and adj<=1e-8,'Local coordinate transfer failed')
    return y,dict(source_x_sha256=radial.digest(x),embedded_x_sha256=radial.digest(y),
        old_dimension=old.size,new_dimension=shell.size,parent_index_sha256=signature(shell.parent_indices),
        six_jet_relative=(error/ref).tolist(),old_material_control_difference_mm=ring,original_gauge_difference=gauge,
        independent_local_adjoint_relative=adj,absolute_material_C_S_mm=c1.tolist(),signed_meridian_edges=shell.local_edges)


def physical_trace(shell,x,azimuth):
    """Sample both material sides at q=0 and at each original controlled ring; no area quadrature."""
    from q151_ritz import forms
    u=np.arange(azimuth)*2*np.pi/azimuth
    rows=[]
    for side in (1,-1):
        ids=shell.rings[shell.grid.side[shell.rings]==side]
        require(len(ids)==1,'Expected one original control latitude in each hemisphere')
        q=np.array([0.,shell.grid.q[ids[0]]])
        v=shell.sample('shoulder',q,u,side)
        A,B,_,j0=forms(v.grid.y0)
        a,b,_,j=forms(v.jets(x))
        require(np.isfinite(j).all() and np.min(j0)>0 and np.min(j)>0,'Shoulder trace is singular')
        inv=1/j0**2
        ai=(A[2]*inv,-A[1]*inv,A[0]*inv)
        e=np.array([(i-o)/2 for i,o in zip(a,A)])
        k=np.array([i-o for i,o in zip(b,B)])
        sign=-side
        values={}
        for name,vv in (('mid',e),('exterior',e-sign*shell.h*k/2),('interior',e+sign*shell.h*k/2)):
            a0,a1,a2=vv
            mean=.5*(ai[0]*a0+2*ai[1]*a1+ai[2]*a2)
            values[name]=abs(mean)+np.sqrt(np.maximum(0.,mean**2-inv*(a0*a2-a1*a1)))
        values['both_faces']=np.maximum(values['exterior'],values['interior'])
        for ir,label in enumerate(('equator','original_ring')):
            peaks={}
            for name,vv in values.items():
                j=int(np.argmax(vv[ir]))
                peaks[name]=dict(value=float(vv[ir,j]),azimuth_deg=float(np.rad2deg(u[j])))
            rows.append(dict(trace=label,source_q=float(q[ir]),side=side,angular_points=azimuth,peaks=peaks))
    return rows
