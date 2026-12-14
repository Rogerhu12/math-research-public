"""R791 physical Gram, curvature, ordered-chord and whole-waist harmonic normal equations."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse.linalg import LinearOperator,cg
import bent_preloaded_bridge_system as ref
import bent_prebent_waist_fields as field
import r791_prebent_lever_waist_two_jets as geometry
fixed,transformed,clock,stats,dot=ref.fixed,ref.transformed,ref.clock,ref.stats,ref.dot

def residual(F,B,w,par,linear=True):
    return ref.gram_and_curvature_residual(dot, F, B, w, par, linear)


def pairs(F,material,par):
    return ref.ordered_material_pairs(cKDTree, dot, F, material, par)

def far_constraints(pts,material,par):
    return ref.distant_waist_pairs(cKDTree, dot, pts, material, par)

def waist_groups(u,v):
    groups=[]
    for station in np.unique(v):
        s=float(station+geometry.SHIFT)
        if s < -1.e-13 or s > geometry.BEND+1.e-13:continue
        ids=np.flatnonzero(v==station);theta=u[ids]/geometry.R
        order=np.argsort(theta);ids=ids[order];theta=theta[order]
        gaps=np.mod(np.roll(theta,-1)-theta,2*np.pi)
        weight=(gaps+np.roll(gaps,1))/(4*np.pi)
        coeff=[weight]
        for k in (1,2,3):
            coeff.extend((2*weight*np.cos(k*theta),2*weight*np.sin(k*theta)))
        groups.append((s,ids,np.stack(coeff)))
    return groups

def waist_cost(F,B,groups,par,linear):
    if not groups:return 0.,None,None
    K=3*B.shape[2];Jrows=[];rows=[]
    w=par["waist_moment_weight"]/np.sqrt(len(groups))
    for s,ii,weights in groups:
        g=F[ii,2];res=np.sum(g*g,axis=1)-1
        rows.extend(w*(weights@res))
        if linear:
            J=(2*B[ii,2,:,None]*g[:,None,:]).reshape(len(ii),K)
            Jrows.append(w*(weights@J))
    val=np.asarray(rows)
    if not linear:return float(val@val),None,None
    jac=np.concatenate(Jrows)
    return float(val@val),jac.T@jac,jac.T@val

def waist_read(F,groups):
    labels=["constant","cos1","sin1","cos2","sin2","cos3","sin3"];worst={}
    for s,ii,w in groups:
        vals=w@(np.sum(F[ii,2]*F[ii,2],axis=1)-1)
        for k,z in zip(labels,vals):
            if k not in worst or abs(z)>abs(worst[k][1]):worst[k]=[s,float(z)]
    return worst

def system_at(tables,rows,coef,level_floor,par,linear):
    return ref.harmonic_waist_system(dot, far_constraints, field, pairs, residual, waist_cost, tables, rows, coef, level_floor, par, linear)

def objective(tables,base,W,Z,par):
    value=0.;peak=0.
    for i,(t,rows,floor) in enumerate(base):
        c=np.tensordot(W[i],Z,axes=1);v,k,_,_,_,_,_,_=system_at(tables,rows,c,floor,par,False)
        value+=v;peak=max(peak,k)
    return value,peak
