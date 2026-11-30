"""Full finite marked jets for all 60 fields and spatially independent pointwise polar corrections."""
from contextlib import contextmanager
from unittest.mock import patch
import numpy as np
import r938_signed_spatial_pose_blend_rows_and_connection_bounds as initial
from r938_signed_spatial_pose_blend_rows_and_connection_bounds import reference,columns,gram_radius,weights
from r938_pose_blend_with_independent_registered_cartesian_marks import six,polar_increment,EPS,L

def operands(s,p,q,cols):
    body=six(s,p,q).reshape(6,-1,3)
    variations=np.stack([six(s,p,q,np.eye(len(q))[j]).reshape(6,-1,3) for j in cols],axis=-1) if cols else np.zeros(body.shape+(0,))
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



def drift(s,p,q,cols):
    sk=columns(s);pk=columns(p);V,MV=reference(sk,pk)
    delta=weights(q[:36],s,p)[0][:,:,None,None];PV=V+delta*MV
    D=gram_radius(s)[0][:,None,None];Y=six(s,p,q);J=np.stack((Y[1],Y[2]/D),axis=-1)
    H=J-PV;dH=[]
    for j in cols:
        d=np.eye(len(q))[j];dw=weights(q[:36],s,p,d[:36])[0][:,:,None,None]
        dY=six(s,p,q,d);dH.append(np.stack((dY[1],dY[2]/D),axis=-1)-dw*MV)
    error=np.linalg.norm(H,ord=2,axis=(-2,-1))
    loss=np.linalg.norm(PV.swapaxes(-1,-2)@PV-np.eye(2),ord=2,axis=(-2,-1))
    bound=loss+2*np.linalg.norm(PV,ord=2,axis=(-2,-1))*error+error**2
    actual=np.linalg.norm(J.swapaxes(-1,-2)@J-np.eye(2),ord=2,axis=(-2,-1))
    deficit=np.max(actual-bound)
    if not np.isfinite(bound).all() or deficit>2.e-11*(1.+np.max(actual)):
        raise ArithmeticError('actual physical Gram is outside the direct finite matrix bound')
    jac=np.column_stack([a.ravel() for a in dH]) if dH else np.zeros((H.size,0))
    return H.ravel(),jac,dict(physical_gram=float(actual.max()),direct_matrix_bound=float(bound.max()),
         roundoff_deficit=float(deficit),max_physical_column_error=float(error.max()),no_continuous_certification=True)



@contextmanager
def registered_operators():
    with patch.object(initial,'operands',operands),patch.object(initial,'drift',drift):
        yield


def mark(s,p,q):
    from r938_signed_spatial_pose_blend_rows_and_connection_bounds import sym
    G=operands(s,p,q,[])[4]
    eta=np.max(abs(np.linalg.eigvalsh(sym(G))-1.),axis=1).reshape(len(s),len(p))
    ix=np.flatnonzero((s>.035)&(s<L-.035))
    a,b=np.unravel_index(np.argmax(eta[ix]),(len(ix),len(p)));a=ix[a]
    return float(s[a]),float(p[b]),dict(chosen_eta=float(eta[a,b]),whole_net_peak=float(eta.max()),
             radial_window=[.035,L-.035],source=[float(s[a]),float(p[b])])


def polar_proposals(q,grids):
    marks=[mark(s,p,q) for s,p in grids];cols=np.arange(36,60);units=np.eye(60)[cols]
    rows=[];rhs=[];out=[];details=[]
    for s,p,rec in marks:
        inc,one=polar_increment(s,p,q);S,P=np.array([s]),np.array([p]);D=gram_radius(S)[0][0]
        def flatten(d):
            b=six(S,P,q,d)[:,0,0]
            return np.r_[b[0],b[1],b[2]/D]
        mat=np.column_stack([flatten(d) for d in units]);target=flatten(inc)
        out.append(inc);rows.append(mat);rhs.append(target);details.append(dict(**rec,**one))
    A=np.row_stack(rows);b=np.concatenate(rhs)
    x,_,rank,sigma=np.linalg.lstsq(A,b,rcond=1.e-11)
    raw=np.zeros(60);raw[cols]=x
    info=dict(marks=details,two_mark_rank=int(rank),singular_values=sigma.tolist(),
              relative_two_mark_target_residual=float(np.linalg.norm(A@x-b)/max(1.e-12,np.linalg.norm(b))))
    return [('two actual registered marks',raw)]+[(f'actual mark grid {k}',d) for k,d in enumerate(out)],info
