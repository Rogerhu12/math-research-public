"""Both unfilled metric equations and the two signed curvature and chord measurements on the true closed rings."""
from contextlib import contextmanager
from unittest.mock import patch
import numpy as np
from r938_balanced_three_moment_clock_and_cartesian_angular_primitive import field as six,gram_radius
import r938_signed_spatial_pose_blend_rows_and_connection_bounds as measured

def operands(s,p,q,cols):
    body=six(s,p,q).reshape(6,-1,3)
    variations=np.stack([six(s,p,q,np.eye(36)[j]).reshape(6,-1,3) for j in cols],axis=-1) if cols else np.zeros(body.shape+(0,))
    D=np.repeat(gram_radius(s)[0],len(p))[:,None]
    x,t,v,ss,sp,pp=body;dx,dt,dv,dss,dsp,dpp=variations
    v=v/D;dv=dv/D[:,:,None];sp=sp/D;dsp=dsp/D[:,:,None];pp=pp/D**2;dpp=dpp/D[:,:,None]**2
    cross=np.cross(t,v);area=np.linalg.norm(cross,axis=1)
    if not np.isfinite(area).all() or np.min(area)<1.e-10:raise ValueError('degenerate sampled registered pose-blend')
    n=cross/area[:,None]
    dc=np.cross(np.moveaxis(dt,1,2),v[:,None,:])+np.cross(t[:,None,:],np.moveaxis(dv,1,2))
    dn=np.moveaxis(dc-n[:,None,:]*np.einsum('nij,nj->ni',dc,n)[:,:,None],2,1)/area[:,None,None]
    def dot(a,b):return np.einsum('ij,ij->i',a,b)
    def d(a,b):return np.einsum('ni,nik->nk',a,b)
    G=np.stack((dot(t,t),dot(t,v),dot(v,v)),axis=1)
    dG=np.stack((2*d(t,dt),d(v,dt)+d(t,dv),2*d(v,dv)),axis=1)
    II=np.stack((dot(ss,n),dot(sp,n),dot(pp,n)),axis=1)
    dII=np.stack([d(y,dn)+d(n,dy) for y,dy in ((ss,dss),(sp,dsp),(pp,dpp))],axis=1)
    return x,dx,n,dn,G,dG,II,dII,area




def extra(s,p,q,cols):
    D,U=gram_radius(s)[:2];D=D[:,None,None];U=U[:,None]
    Y=six(s,p,q);T=Y[1];B=Y[2]/D;Bp=Y[5]/D
    def dot(a,b):return np.sum(a*b,axis=-1)
    # For exact target G, these are E_s/2, E_phi/(2D), and F_phi.
    # The E_phi row here uses the actual unnormalized derivative Y_sphi before division by D.
    v=np.stack((dot(T,Y[3]),dot(T,Y[4])/D[:,:,0],U+dot(T,Bp)),axis=-1)
    J=[]
    for j in cols:
        d=six(s,p,q,np.eye(36)[j]);dt=d[1]
        J.append(np.stack((dot(dt,Y[3])+dot(T,d[3]),
                (dot(dt,Y[4])+dot(T,d[4]))/D[:,:,0],
                dot(dt,Bp)+dot(T,d[5]/D)),axis=-1).ravel())
    A=np.column_stack(J) if J else np.zeros((v.size,0))
    h=np.stack((dot(T,T)-1,dot(T,B),dot(B,B)-1),axis=-1)
    if not np.isfinite(v).all() or not np.isfinite(A).all() or np.max(abs(h[:,:,2]))>2.e-9:
        raise ArithmeticError('direct full-period tangent does not have the prescribed circumference')
    return .035*v.ravel(),.035*A,dict(relative_gram_maxima=np.max(abs(h),axis=(0,1)).tolist(),
          max_abs_differential_compatibility=np.max(abs(v),axis=(0,1)).tolist(),full_angular_gram_analytic=True,
          whole_surface_metric_or_reach_certified=False)


@contextmanager
def full_ring_operators():
    with patch.object(measured,'operands',operands),patch.object(measured,'drift',extra):
        yield
