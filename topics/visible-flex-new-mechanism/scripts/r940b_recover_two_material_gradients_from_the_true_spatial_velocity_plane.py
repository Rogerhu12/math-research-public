"""Pointwise two-rate polar targets with common globally integrable spherical position coefficients."""
import numpy as np
from scipy.linalg import lstsq
from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import TwoCoordinates,observations
from r940b_three_physical_fibre_translations_of_true_material_constellations import clock
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def rot_scalar(y,angle,axis):
    c=np.cos(angle).reshape((-1,)+(1,)*(y.ndim-1));s=np.sin(angle).reshape(c.shape)
    return c*y+s*np.cross(axis,y)+(1.-c)*np.sum(y*axis,axis=-1,keepdims=True)*axis


def rank_two_targets(op,X,S,t,h,co,policy,include_jac=True):
    s,cc,_,_,w=op.field(S,t,co);first=op.first;val=s[:,0]
    Q,Qp,_,_=first.frame.value(t,val)
    y,J=op.apply(X,S,t,co,True) if include_jac else (op.apply(X,S,t,co),None)
    err,curv,_,L,_=spectra(y,h)
    base=np.einsum('nij,nkj->nki',Q,X[:,1:3])
    if hasattr(first,'transported'):
        inner=first.transported(S,t)
        if inner is not None:base=base+inner[:,1:3]
    T0=rot_scalar(base,w[:,0],op.axis)
    arm=X[:,0]-op.center-first.d*(val[:,None]-.5)*first.e
    v1=rot_scalar(np.einsum('nij,nj->ni',Qp,arm),w[:,0],op.axis)
    v2=np.cross(op.axis,y[:,0]-op.center)+op.pitch*op.axis
    r1=np.linalg.norm(v1,axis=1);r2=np.linalg.norm(v2,axis=1);ort=np.cross(v1,v2);area=np.linalg.norm(ort,axis=1)
    live=(s[:,0]>1.e-6)&(s[:,0]<1.-1.e-6)&(r1>2.e-7*first.d)&(r2>2.e-7*first.d)&(area>3.e-6*r1*r2)
    ids=np.flatnonzero(live)
    if not len(ids):return None
    n=ort[ids]/area[ids,None];u1=v1[ids]/r1[ids,None]
    U=np.stack((u1,np.cross(n,u1)),axis=2)
    T=L[ids]@T0[ids];present=L[ids]@y[ids,1:3];k=(T@n[:,:,None])[:,:,0]
    gram=np.eye(2)[None]-k[:,:,None]*k[:,None,:]
    val,V=np.linalg.eigh(gram);H=(V*np.sqrt(np.maximum(val,0.))[:,None,:])@V.swapaxes(1,2)
    p,_,v=np.linalg.svd(H@present@U)
    o=p@v
    if policy in ('proper','reversing'):
        sign=1. if policy=='proper' else -1.
        change=np.where(np.linalg.det(o)*sign<0.,-1.,1.)
        p=p.copy();p[:,:,1]*=change[:,None];o=p@v
    target=k[:,:,None]*n[:,None,:]+H@o@U.swapaxes(1,2)
    diag=dict(time=float(t),regular_rows=len(ids),omitted_at_rank_or_endpoint=len(S)-len(ids),
              point_floor_max=float(np.maximum(0.,np.sum(k*k,axis=1)-1.).max()),
              local_opposite_factor_count=int(np.sum(np.linalg.det(o)<0.)),
              measured_tangent_to_point_target=float(np.max(np.linalg.norm(target-present,axis=(1,2)))))
    if not include_jac:return diag
    jac=np.einsum('nij,njck->nick',L[ids],J[ids,1:3])
    return target-present,jac,np.max(abs(err[ids]),axis=1),np.max(abs(curv[ids]),axis=1),diag


@measured('B0_two_velocity_entire_sphere_orthogonal_plane_targets_and_the_actual_physical_position_response')
def fit_polar(op,start,S,ph,h,D,pairs,orientation,policy='nearest'):
    q=np.array(start,float);rows=[];best=q.copy()
    first=observations(op,q,S,ph,h,D,pairs,orientation)[0];best_merit=float(np.max(first));initial=best_merit
    for it in range(3):
        jac=[];rhs=[];diagnostics=[]
        for t,x in ph:
            rec=rank_two_targets(op,x,S,t,h,q,policy if it==0 else 'nearest')
            if rec is None:continue
            r,j,eta,kap,diag=rec
            weights=np.sqrt(.20+np.minimum(eta,5.)**2+.4*np.minimum(np.maximum(0.,.1*D*kap-1.),4.)**2)
            jac.append((j*weights[:,None,None,None]).reshape(-1,len(q)))
            rhs.append((r*weights[:,None,None]).ravel());diagnostics.append(diag)
        if not jac:break
        value,full_j=observations(op,q,S,ph,h,D,pairs,orientation,True)
        worst=np.unique(np.r_[np.argsort(value)[-90:],np.where(value>0.9*np.max(value))[0]])
        excess=np.maximum(0.,value[worst]-.75*float(value.max()))
        jac.append(np.sqrt(3.)*full_j[worst]);rhs.append(-np.sqrt(3.)*excess)
        A=np.vstack(jac);b=np.concatenate(rhs);scale=np.maximum(1.e-5,np.linalg.norm(A,axis=0))
        delta=lstsq(np.vstack((A/scale,.055*np.eye(len(q)))),np.r_[b,np.zeros(len(q))],
                    cond=2.e-11,lapack_driver='gelsd')[0]/scale
        # Bound the change in the actually represented global first logit and second screw angle.
        n=len(q)//3;max_change=0.
        z=op.first.material_field(S)[1][:,0]@delta[:n]
        for t,_ in ph:
            _,_,_,W,_=op.field(S,t,q)
            max_change=max(max_change,float(np.max(abs(W[:,0]@delta[n:]))))
        delta*=min(1.,.85/max(1.e-12,np.max(np.abs(z))),.55/max(1.e-12,max_change))
        line=[];selected=None
        for gain in (1.,.55,.20,.06,-.12):
            c=q+gain*delta
            try:
                v=observations(op,c,S,ph,h,D,pairs,orientation)[0]
                true=float(np.max(v));smooth=float(np.mean(np.maximum(v,0.)**2)**.5);line.append((gain,true,smooth))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                line.append((gain,None,str(ex)));continue
            obj=true+.07*smooth
            if selected is None or obj<selected[0]:selected=(obj,true,c)
        current=float(np.max(value)+.07*np.mean(np.maximum(value,0.)**2)**.5)
        rows.append(dict(phase_models=diagnostics,current=current,line=line))
        if selected is None or selected[0]>=current-1.e-10:break
        _,val,q=selected
        if val<best_merit:best_merit=val;best=q.copy()
    return best,dict(initial_true_peak=initial,final_true_peak=best_merit,first_factor_policy=policy,iterations=rows)
