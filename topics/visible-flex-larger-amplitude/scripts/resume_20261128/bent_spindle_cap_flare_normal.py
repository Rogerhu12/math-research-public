"""R796 full fixed metric and all three Fourier tensor rows on both cuffs and the body."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse.linalg import LinearOperator,cg
import bent_preloaded_bridge_system as ref
import bent_spindle_cap_flare_fields as field
import r796_spindle_cap_complete_lever as geometry
transformed,clock,stats,dot=ref.transformed,ref.clock,ref.stats,ref.dot

def fixed(z,B):
    vals=[ref.fixed(z,B[:,:,:,i]) for i in range(3)]
    return vals[0][0],np.stack([w[1] for w in vals],axis=-1),vals[0][2]

def residual(F,B,w,par,linear=True):
    return ref.gram_and_curvature_residual(dot, F, B, w, par, linear)


def pairs(F,material,par):
    return ref.ordered_material_pairs(cKDTree, dot, F, material, par)

def far_constraints(pts,material,par):
    return ref.distant_waist_pairs(cKDTree, dot, pts, material, par)

def station_groups(chart,u,v):
    if chart not in ("cylinder","end+","end-","cap-normal+","cap-normal-","cap+","cap-"):
        return []
    groups=[]
    for station in np.unique(v):
        ids=np.flatnonzero(v==station)
        theta=u[ids]/geometry.R
        ids=ids[np.argsort(theta)];theta=u[ids]/geometry.R
        gaps=np.mod(np.roll(theta,-1)-theta,2*np.pi)
        w=(gaps+np.roll(gaps,1))/(4*np.pi);p=[w]
        for m in (1,2,3,4,6):p.extend((2*w*np.cos(m*theta),2*w*np.sin(m*theta)))
        groups.append((float(station),ids,np.stack(p)))
    return groups

def station_tensor(F):
    a,b=F[:,1],F[:,2]
    return np.stack((dot(a,a)-1,np.sqrt(2.)*dot(a,b),dot(b,b)-1),axis=1)

def waist_cost(F,B,groups,par,linear):
    if not groups:return 0.,None,None
    K=3*B.shape[2];rows=[];Jrows=[]
    w=par["waist_moment_weight"]/np.sqrt(len(groups));vals=station_tensor(F)
    for s,ii,P in groups:
        rows.extend((w*(P@vals[ii])).ravel())
        if linear:
            a,b=F[ii,1,None,:],F[ii,2,None,:]
            X,Y=B[ii,1],B[ii,2]
            js=np.stack(((2*X*a).reshape(len(ii),K),
                         (np.sqrt(2.)*(X*b+Y*a)).reshape(len(ii),K),
                         (2*Y*b).reshape(len(ii),K)),axis=1)
            Jrows.append((w*np.einsum("ai,ick->ack",P,js)).reshape(-1,K))
    r=np.asarray(rows)
    if not linear:return float(r@r),None,None
    J=np.concatenate(Jrows)
    return float(r@r),J.T@J,J.T@r

def waist_read(F,groups):
    if not groups:return []
    vals=station_tensor(F);worst=None;locations=None
    for s,ids,p in groups:
        a=p@vals[ids]
        if worst is None:
            worst=a.copy();locations=np.full(a.shape,s)
        else:
            mask=abs(a)>abs(worst);worst[mask]=a[mask];locations[mask]=s
    return np.stack((locations,worst),axis=-1).tolist()

def system_at(tables,rows,coef,level_floor,par,linear):
    return ref.harmonic_waist_system(dot, far_constraints, field, pairs, residual, waist_cost, tables, rows, coef, level_floor, par, linear)

def objective(tables,base,W,Z,par):
    value=0.;peak=0.
    for i,(t,rows,floor) in enumerate(base):
        c=np.tensordot(W[i],Z,axes=1);v,k,_,_,_,_,_,_=system_at(tables,rows,c,floor,par,False)
        value+=v;peak=max(peak,k)
    return value,peak
