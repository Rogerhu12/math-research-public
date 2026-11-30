"""Joint angular cone cuts on finite body velocities and the actual signed geometric rows."""
import numpy as np
from scipy.optimize import linprog
from r935_right_invariant_frame_with_free_cap_displacements import VelocityMesh


def data(S,grids):
    side_data=[[],[]];D=S.basis
    for g in grids:
        C=VelocityMesh(S,g,0.)
        # radial_data returns (radius, radius_y, radius_yy, meridional_speed, speed_y).
        r,_,_,m,_=S.base.radial_data(g.y)
        for j,ids in enumerate((C.upper,C.lower)):
            y=C.field_y[ids];p=C.angle[ids];q=S.q[j];P=C.original[ids].copy()
            P+=np.einsum('nkj,ka->nja',D.xyz(y,p),q[D.npose:].reshape(-1,3))
            u=P[:,1];B=P[:,2]/np.repeat(r,g.p.size)[:,None]
            h=D.values(y);speed=np.repeat(m,g.p.size)
            z=h@q[:D.npose].reshape(-1,6);u=(u+np.cross(z[:,:3],P[:,0])+z[:,3:])/speed[:,None]
            # Each rate column is an angular velocity or translation in the instantaneous body frame.
            w=np.concatenate((np.cross(np.eye(3)[None],P[:,None,0,:]),np.broadcast_to(np.eye(3),(len(P),3,3))),axis=1)
            J=(h[:,:,None,None]*w[:,None]/speed[:,None,None,None]).reshape(len(P),D.npose,3)
            side_data[j].append((u,B,J))
    return [tuple(np.concatenate(x) for x in zip(*lst,strict=True)) for lst in side_data]


def cone_step(S,ds,physical,kinds,c):
    d=S.basis;n=2*d.npose;rest=c['physical_weights'];nd=n+len(kinds)+1
    A=[];B=[];meta=[]
    def cut(key,vec,residual):
        row=np.zeros(nd);row[:n]=vec;row[n+key]=-1.;A.append(row);B.append(-float(residual))
    idx=np.concatenate([np.arange(d.npose),d.side_count+np.arange(d.npose)])
    for k,val,J in physical:
        if k!='metric':cut(kinds.index(k),J[idx],val)
    limits=c['cone_rate_box'];bounds=[(-limits,limits)]*n+[(0,None)]*(len(kinds)+1)
    center=np.zeros(n);dset=[]
    for side,(u,b,J) in enumerate(ds):
        sig=np.linalg.norm(b,axis=1);T=b/sig[:,None];xi=np.sum(u*T,axis=1)
        perp=u-xi[:,None]*T;nn=np.linalg.norm(perp,axis=1)
        if np.min(nn)<=1e-12:raise ArithmeticError('undefined transverse cone direction')
        dset.append((u,T,J,sig,perp/nn[:,None],side))
    target=max(c['cone_eta'],max(float(np.max(abs(x[3]**2-1))) for x in dset)+.01)
    if not 0<target<1:raise ValueError('fixed circumferential Gram needs Cartesian repair before lower cone')
    lo,hi=1-target,1+target
    for it in range(c['cone_rounds']):
        maximum=-np.inf
        for u,T,J,sig,normal,side in dset:
            sl=slice(side*d.npose,(side+1)*d.npose);U=u+np.einsum('k,nki->ni',center[sl],J)
            xi=np.sum(U*T,axis=1);P=U-xi[:,None]*T;up=hi/(hi-sig**2);down=lo/(sig**2-lo)
            nn=np.sqrt(np.sum(P*P,axis=1)+up*xi**2)
            need=np.sqrt(lo+down*xi**2)
            val=(nn-np.sqrt(hi),need-np.sum(normal*U,axis=1))
            for vv,du in zip(val,((P+up[:,None]*xi[:,None]*T)/np.maximum(nn[:,None],1e-15),
                                down[:,None]*xi[:,None]*T/need[:,None]-normal),strict=True):
                maximum=max(maximum,float(vv.max()))
                for i in np.argsort(vv)[-c['cone_cuts']:]:
                    z=np.zeros(n);z[sl]=J[i]@du[i]
                    cut(len(kinds),z,vv[i]-z@center)
        obj=np.r_[np.zeros(n),rest,c['cone_weight']]
        # A bounded coefficient range and a small positive absolute-increment penalty.
        mat=np.zeros((len(A)+2*n,nd+n));mat[:len(A),:nd]=A
        mat[len(A):len(A)+n,:n]=np.eye(n);mat[len(A)+n:,:n]=-np.eye(n)
        mat[len(A):len(A)+n,nd:]=-np.eye(n);mat[len(A)+n:,nd:]=-np.eye(n)
        lp=linprog(np.r_[obj,np.full(n,.002/n)],A_ub=mat,b_ub=np.r_[B,np.zeros(2*n)],
                   bounds=bounds+[(0,None)]*n,method='highs')
        meta.append(dict(round=it,maximum=float(maximum),success=lp.success))
        if not lp.success:return None,dict(rounds=meta,eta=target)
        nextx=lp.x[:n]
        if np.max(abs(nextx-center))<1e-7:break
        center=nextx
    v=np.zeros(S.basis.count);v[idx]=center
    return v,dict(rounds=meta,requested_eta=target,continuous_cone_certified=False)
