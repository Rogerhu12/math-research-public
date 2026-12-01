"""Fit a common actual SE(3) pose on each whole finite-Fourier latitude and integrate its proposed rates."""
import numpy as np
from numpy.polynomial.legendre import Legendre
from scipy.optimize import least_squares
from scipy.linalg import expm
from scipy.spatial.transform import Rotation
from r935_free_proper_pose_and_translation_of_each_actual_unit_tangent_latitude import setup


def coordinates(C,q):
    F=C.six(q);ix=C.inside
    dual=C.frame
    theta=np.einsum('ni,nid->nd',dual[:,:,0],F[ix,1:3])
    bearing=np.einsum('ni,nid->nd',dual[:,:,1],F[ix,1:3])*C.sin[:,None]
    return F[ix,0],-theta/C.sin[:,None],bearing


def uniform(model,stages,degree,radial,mid,cfg):
    m=model['m'];K=1+2*sum(h*m for h,axis in stages)
    z=np.linspace(-cfg['latitude_limit'],cfg['latitude_limit'],cfg['radial_nodes'])
    count=4*K+3;p=np.arange(count)*2*np.pi/count;s=np.sqrt(1-z*z)
    n=np.stack((s[:,None]*np.cos(p),s[:,None]*np.sin(p),np.broadcast_to(z[:,None],(len(z),count))),axis=-1).reshape(-1,3)
    C=setup(n,np.ones(len(n)),model,stages,degree,radial,mid)
    return C,z,count


def get_targets(C,mid,z,q,count):
    _,az,ap=coordinates(C,mid);P,Y,T=coordinates(C,q)
    shape=(len(z),count,3)
    return P.reshape(shape),Y.reshape(shape),T.reshape(shape),az.reshape(shape),ap.reshape(shape)


def rate(Y,P,T,A,B,start,cfg):
    G=(B*B).sum(axis=1);F=(A*B).sum(axis=1);E=(A*A).sum(axis=1);m=np.sqrt(E-F**2/G)
    tangent=T/np.sqrt(G)[:,None]
    target=(Y-(F/G)[:,None]*T)/m[:,None]
    # A common physical translation and angular velocity act on every material bearing.
    frame=np.concatenate((np.cross(np.eye(3)[None,:,:],P[:,None,:]),np.broadcast_to(np.eye(3),(len(P),3,3))),axis=1)/m[:,None,None]
    C=np.einsum('nkd,nd->nk',frame,tangent);f=(target*tangent).sum(axis=1)
    # The residual outside the column span measures the bearing shear that every pose leaves on this actual ring.
    shear=np.linalg.lstsq(C,-f,rcond=1e-12)[0];left=f+C@shear
    def fun(u):
        U=target+np.einsum('nkd,k->nd',frame,u)
        return np.r_[np.sum(U*U,axis=1)-1,np.sqrt(2)*(f+C@u),cfg['rate_ridge']*(u-start)]
    def jac(u):
        U=target+np.einsum('nkd,k->nd',frame,u)
        return np.vstack((2*np.einsum('nkd,nd->nk',frame,U),np.sqrt(2)*C,cfg['rate_ridge']*np.eye(6)))
    ans=least_squares(fun,start,jac=jac,max_nfev=cfg['rate_nfev'],bounds=(-cfg['rate_cap'],cfg['rate_cap']))
    return ans.x,dict(rms_unremovable_shear=float(np.linalg.norm(left)/np.sqrt(len(left))),rank=int(np.linalg.matrix_rank(C)),
                       before=float(np.max(abs(fun(np.zeros(6))[:2*len(P)]))),after=float(np.max(abs(fun(ans.x)[:2*len(P)]))))


def integrate(z,rates,degree):
    poses=[np.eye(4)]
    for i in range(len(z)-1):
        a,b=.5*(rates[i]+rates[i+1])[:3],.5*(rates[i]+rates[i+1])[3:]
        x,y,w=a
        M=np.array([[0.,-w,y,b[0]],[w,0.,-x,b[1]],[-y,x,0.,b[2]],[0.,0.,0.,0.]])
        poses.append(poses[-1]@expm((z[i+1]-z[i])*M))
    mid=np.argmin(abs(z));base=np.linalg.inv(poses[mid]);poses=np.array([base@a for a in poses])
    angles=np.unwrap(Rotation.from_matrix(poses[:,:3,:3]).as_euler('xyz'),axis=0)
    values=np.column_stack((angles,poses[:,:3,3]))
    H=np.column_stack([Legendre.basis(i)(z)-Legendre.basis(i)(0.) for i in range(1,degree+1)])
    return np.linalg.lstsq(H,values,rcond=1e-12)[0].T.ravel()


def proposals(C,z,count,mid,p,cfg):
    from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
    ts=np.array(cfg['rate_times']);M=np.column_stack((ts,ts**2,ts**3));out=[];records=[]
    for gain in cfg['lateral_seeds']:
        targets=[];data=[]
        for t in ts:
            P,Y,T,A,B=get_targets(C,mid,z,value(p,t),count)
            rates=[];rows=[]
            for i,v in enumerate(z):
                direction=np.array([gain*np.cos(np.pi*v/2),0.,0.,0.,gain*v,0.])*t
                u,row=rate(Y[i],P[i],T[i],A[i],B[i],direction,cfg);rates.append(u);rows.append(row)
            targets.append(integrate(z,np.array(rates),C.radial));data.append(rows)
        coef=np.linalg.solve(M,np.array(targets));candidate=[v.copy() for v in p]
        for j in range(3):candidate[j+1][C.spin_count:]=coef[j]
        out.append(candidate);records.append(dict(lateral_gain=gain,rows=data))
    return out,records
