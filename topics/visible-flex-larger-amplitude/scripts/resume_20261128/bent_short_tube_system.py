"""R776 physical Gauss-Newton with actual spectral shape inequalities and active peak Gram rows."""
from pathlib import Path as _material_path_v2
import importlib.util as _material_loader_v2
_material_spec_v2 = _material_loader_v2.spec_from_file_location("_resume_20261128_material_formulas", _material_path_v2(__file__).with_name("shared_material_formulas.py"))
_material_formulas_v2 = _material_loader_v2.module_from_spec(_material_spec_v2)
_material_spec_v2.loader.exec_module(_material_formulas_v2)
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse.linalg import LinearOperator,cg
import bent_preloaded_bridge_system as ref
import bent_short_tube_fields as field
fixed,transformed,clock,stats,dot=ref.fixed,ref.transformed,ref.clock,ref.stats,ref.dot

def residual(F,B,w,par,linear=True):
    return ref.gram_and_curvature_residual(dot, F, B, w, par, linear)


def pairs(F,material,par):
    return ref.ordered_material_pairs(cKDTree, dot, F, material, par)

def system_at(tables,rows,coef,level_floor,par,linear):
    K=coef.size;H=np.zeros((K,K)) if linear else None;G=np.zeros(K) if linear else None
    obj=0.;peak=0.;fs=[];mat=[];chunk=par["jac_chunk"];move_basis=0.
    for (B,w,pos0),f0 in zip(tables,rows):
        arr=[]
        for i in range(0,len(f0),chunk):
            ix=slice(i,i+chunk);F,D=field.apply(f0[ix],B[ix],coef,level_floor,linear)
            r,J,op,ar,pk=residual(F,D,w[ix],par,linear);arr.append(F)
            obj+=float(r@r);peak=max(peak,float(op.max()))
            if linear:H+=J.T@J;G+=J.T@r
        fs.append(np.concatenate(arr));mat.append(pos0)
    F=np.concatenate(fs);coords=np.concatenate(mat)
    # Exact active rows of the sum of the largest pointwise Gram Frobenius deficits.
    vv,ww=F[:,1],F[:,2]
    ra,rb,rc=dot(vv,vv)-1,np.sqrt(2.)*dot(vv,ww),dot(ww,ww)-1
    loss=ra*ra+rb*rb+rc*rc
    npeak=min(len(F),par["gram_peak_count"])
    ids=np.argpartition(loss,len(F)-npeak)[-npeak:]
    wg=par["gram_peak_weight"]/np.sqrt(npeak)
    obj+=float(wg*wg*np.sum(loss[ids]))
    if linear:
        start=0
        for (B,wwt,pos),f0 in zip(tables,rows):
            where=ids[(ids>=start)&(ids<start+len(B))]
            if len(where):
                ind=where-start
                _,der=field.apply(f0[ind],B[ind],coef,level_floor,True)
                X,Y=der[:,1],der[:,2]
                vr,wr=vv[where,None,:],ww[where,None,:]
                JJ=wg*np.concatenate(((2*X*vr).reshape(len(where),K),
                       (np.sqrt(2.)*(X*wr+Y*vr)).reshape(len(where),K),(2*Y*wr).reshape(len(where),K)),axis=0)
                rr=wg*np.r_[ra[where],rb[where],rc[where]]
                H+=JJ.T@JJ;G+=JJ.T@rr
            start+=len(B)
    ii,jj,r,n,ar=pairs(F,coords,par);w=par["pair_weight"]/np.sqrt(par["worst_pairs"])
    obj+=float(w*w*(r@r))
    if len(ii) and linear:
        chosen,inv=np.unique(np.r_[ii,jj],return_inverse=True);i0,j0=np.split(inv,2)
        D=np.empty((len(chosen),6,K//3,3));start=0
        for (B,ww,pos),f0 in zip(tables,rows):
            loc=np.flatnonzero((chosen>=start)&(chosen<start+len(B)))
            if len(loc):
                idx=chosen[loc]-start
                D[loc]=field.apply(f0[idx],B[idx],coef,level_floor,True)[1]
            start+=len(B)
        delta=F[jj,0]-F[ii,0];length=np.sqrt(dot(delta,delta)+par["chord_smoothing"]**2)
        sc=dot(n[ii],delta);sg=np.sign(sc)
        v=2*sg[:,None]*n[ii]/length[:,None]-(2*abs(sc)/length**3+1/(par["radius"]*length))[:,None]*delta
        hp=(delta-sc[:,None]*n[ii])*(2*sg/(length*np.maximum(ar[ii],1.e-14)))[:,None]
        j=(D[j0,0]-D[i0,0])*v[:,None,:]+D[i0,1]*np.cross(F[ii,2],hp)[:,None,:]+D[i0,2]*np.cross(hp,F[ii,1])[:,None,:]
        j=j.reshape(len(r),K)*w;H+=j.T@j;G+=j.T@(r*w)
    return obj,peak,H,G,len(r),float(r.max(initial=0.))

def shape_step(tables,base,W,Z,par):
    return _material_formulas_v2.shape_step(LinearOperator, cg, field, np, system_at, tables, base, W, Z, par)

def objective(tables,base,W,Z,par):
    value=0.;peak=0.
    for i,(t,rows,floor) in enumerate(base):
        c=np.tensordot(W[i],Z,axes=1);v,k,_,_,_,_=system_at(tables,rows,c,floor,par,False)
        value+=v;peak=max(peak,k)
    return value,peak
