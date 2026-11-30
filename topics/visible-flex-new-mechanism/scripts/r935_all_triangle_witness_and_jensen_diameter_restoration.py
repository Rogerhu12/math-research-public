"""Finite convex whole-mesh diameter and fixed-witness/whole-opposite-mesh separation on Cartesian steps."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.distance import cdist
from r935_closed_r937_core_and_two_true_wings import assembly
from r935_disconnected_hard_grips_and_bidirectional_whole_image_separation import separation
from r935_actual_whole_image_witness_and_signed_restoration_columns import triangle_sites
from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase,diameter_pair
from r935_full_log_metric_and_ordered_contact_spline_derivatives import sample_row
from r935_bounded_signed_contact_rows_and_close_material_pairs import contact_model


def inverse_vector(phase,i,v):
    c,s=np.cos(phase.beta),np.sin(phase.beta);x,y,z=v
    return np.array([c*x-s*y,s*x+c*y,phase.sign[i]*z])


def packs(surface,grids,level):
    ans=[]
    for grid in grids:
        o=grid.observer;order=max(4,o.order+3)
        A,B=[assembly(surface,o.y,o.p,b,order) for b in (0.,np.pi)]
        zero,pi=Phase(surface,grid,0.),Phase(surface,grid,np.pi)
        diameter,idx=diameter_pair(zero.base[:,0])
        info=separation(A,B,.30*diameter+level['macro_clearance'])
        witness=info['witness']
        if witness is None:raise ArithmeticError('no positive separation at the proposed phases')
        if witness['direction']==0:src,tgt,faces=zero,pi,B['faces']
        else:src,tgt,faces=pi,zero,A['faces']
        i=witness['index'];x=src.base[i,0];T=tgt.base[:,0];distance,weights=triangle_sites(x,T,faces)
        ans.append((zero,pi,src,tgt,faces,i,distance,weights,diameter,idx))
    return ans


def localized(basis,ph,i,axis,wy,wp):
    if ph.iy[i]<0:return None
    y=ph.y[ph.iy[i]];p=ph.p[ph.ip[i]]+ph.beta
    t=basis.radial.t;gy=np.array([t[k+1:k+4].mean() for k in range(3,3+basis.radial_count)])
    gp=2*np.pi*np.arange(basis.count)/basis.count
    dy=(gy-y)/wy;da=2*np.sin((gp-p)/2)/wp
    h=np.exp(-.5*(dy[:,None]**2+da[None,:]**2)).ravel()
    return h[:,None]*inverse_vector(ph,i,axis)[None,:]


def controls(basis,data,others,level):
    initial=list(others);a=level['macro_trust']
    for zero,pi,src,tgt,faces,i,d,ws,D,idx in data:
        j=int(np.argmin(d));nearest=faces[j];z=src.base[i,0]-ws[j]@tgt.base[nearest,0]
        if d[j]<1e-9:raise ArithmeticError('fixed witness lies on opposite finite surface')
        z/=d[j]
        frame=(zero.base[idx[0],0]-zero.base[idx[1],0])/D
        points=[(src,i,z),(zero,idx[0],frame),(zero,idx[1],-frame)]+[(tgt,q,-z) for q in nearest]
        for phase,site,axis in points:
            for wy,wp in level['macro_widths']:
                h=localized(basis,phase,site,axis,wy,wp)
                if h is not None:initial.append(h)
    cols=[]
    for q in initial:
        n=float(np.max(np.linalg.norm(q,axis=1)))
        if n<1.e-12:continue
        q=q*(a/n)
        # Near-identical local columns are one finite direction for this LP.
        if all(np.max(abs(q-v))>a*1e-6 and np.max(abs(q+v))>a*1e-6 for v in cols):cols.append(q)
    if not cols:raise ValueError('no free physical directions for the two meshes')
    return np.asarray(cols)


def cloud(phase,basis,q):
    Y,P=np.meshgrid(phase.y,phase.p+phase.beta,indexing='ij')
    M=basis.matrices(Y,P)[0];n=len(q)
    a=(M@q.transpose(1,0,2).reshape(basis.size,-1)).reshape(-1,n,3)
    c,s=np.cos(phase.beta),np.sin(phase.beta);x=a[:,:,0].copy();y=a[:,:,1].copy()
    a[:,:,0]=c*x+s*y;a[:,:,1]=-s*x+c*y
    out=np.zeros((len(phase.base),n,3));out[phase.upper]=a;out[phase.lower]=a*[1.,1.,-1.]
    return out


def make_rows(data,basis,q,level,inc):
    n=len(q);rows=[];rhs=[];reports=[];clear=level['macro_clearance'];tiny=1e-11
    for zero,pi,src,tgt,faces,ix,dist,w,D,idx in data:
        X=zero.base[:,0];U=cloud(zero,basis,q);V=cloud(pi,basis,q)
        Ds=D+inc;L=.30*Ds
        radii=np.linalg.norm(U,axis=2).max(axis=1)
        used=0
        for off in range(0,len(X),96):
            stop=min(off+96,len(X));d=cdist(X[off:stop],X)
            # Remaining pairs stay below Ds by the actual vertex trust displacements.
            mask=d+radii[off:stop,None]+radii[None,:]>Ds-tiny
            left,right=np.nonzero(mask);left=left+off;keep=left<right;left=left[keep];right=right[keep]
            if not len(left):continue
            for start in range(0,len(left),512):
                i=left[start:start+512];j=right[start:start+512];delta=X[i]-X[j];v=U[i]-U[j]
                a=2*np.einsum('ij,ikj->ik',delta,v);b=np.sum(v*v,axis=2)
                rows.append(np.c_[a+b,-a+b,np.zeros(len(a))]);rhs.append(Ds*Ds-np.sum(delta*delta,axis=1))
                used+=len(a)
        su,tv=(U,V) if src is zero else (V,U)
        margins=np.linalg.norm(su[ix],axis=1).max()+np.linalg.norm(tv,axis=2).max(axis=1)[faces].max(axis=1)
        near=np.flatnonzero(dist-margins<L+clear+tiny)
        x=src.base[ix,0];T=tgt.base[:,0]
        for j in near:
            if dist[j]<=1e-12:raise ArithmeticError('source on target triangle')
            vertices=faces[j];nrm=(x-w[j]@T[vertices])/dist[j]
            for v in vertices:
                e=float(nrm@(x-T[v]))
                gain=(su[ix]-tv[v])@nrm
                rows.append(np.r_[-gain,gain,1.][None,:]);rhs.append(np.array([e-L]))
        reports.append(dict(diameter=D,ceiling=Ds,pair_rows=used,total_pairs=len(X)*(len(X)-1)//2,
            source=int(ix),source_phase=src.beta,target_phase=tgt.beta,actual_before=float(dist.min()),
            triangle_rows=3*len(near),target_triangles=len(faces)))
    rows.append(np.r_[np.ones(2*n),0.][None,:]);rhs.append(np.ones(1))
    return np.vstack(rows),np.concatenate(rhs),reports


def local_geometry_rows(surface,grids,diffs,basis,q,data,level):
    vectors=q.transpose(0,2,1).reshape(len(q),-1).T
    extra=[];bound=[]
    for d,pack in zip(diffs,data,strict=True):
        zero,_,_,_,_,_,_,_,D,idx=pack
        unit=(zero.base[idx[0],0]-zero.base[idx[1],0])/D
        grad=sample_row(zero,basis,[idx[0]],0,unit[None])-sample_row(zero,basis,[idx[1]],0,unit[None])
        dD=(grad@vectors).ravel()
        for i in range(2):
            kval=d.curv[:,i];t=.03*D*kval;sel=abs(t)>.84
            if not sel.any():continue
            a=(.03*D)*(d.curv_row(i)[sel]@vectors)+(.03*kval[sel,None])*dD[None,:]
            a*=np.sign(t[sel])[:,None]
            extra.append(np.c_[a,-a,np.zeros(len(a))])
            bound.append(np.maximum(.985,abs(t[sel])-.012)-abs(t[sel]))
    P,_,events=contact_model(surface,grids,basis,level['pairs_per_sign'],level['contact_band'])
    if P.shape[0]:
        r=np.concatenate([np.asarray(e['signed_normalized']) for e in events])
        a=P@vectors
        if len(r)!=len(a):raise ValueError('ordered contact row identity mismatch')
        extra.append(np.c_[a,-a,np.zeros(len(a))]);bound.append(np.maximum(-.008,r-.02)-r)
    if not extra:return np.empty((0,2*len(q)+1)),np.empty(0)
    return np.vstack(extra),np.concatenate(bound)


def directions(surface,grids,diffs,basis,others,level):
    data=packs(surface,grids,level);q=controls(basis,data,others,level);n=len(q)
    local,limit=local_geometry_rows(surface,grids,diffs,basis,q,data,level)
    offers=[];records=[]
    for inc in level['macro_diameter_increments']:
        original,rhs,reports=make_rows(data,basis,q,level,inc)
        for guard in (True,False):
            mat=np.vstack([original,local]) if guard else original
            b=np.r_[rhs,limit] if guard else rhs
            c=np.r_[np.full(2*n,1e-7),-1.]
            opt=linprog(c,A_ub=mat,b_ub=b,bounds=[(0.,1.)]*(2*n)+[(-.20,level['macro_clearance'])],
                        method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
            info=dict(status=int(opt.status),message=opt.message,vertices=2*n+1,rows=len(b),true_grids=reports,
                      first_order_curvature_and_contact_rows=len(limit) if guard else 0)
            if opt.success:
                lam=opt.x[:n]-opt.x[n:2*n];coef=np.einsum('k,kij->ij',lam,q)
                info.update(guaranteed_floating_PL_margin=float(opt.x[-1]),linear_excess=float(np.max(mat@opt.x-b)),
                            sum_nonzero_weights=float(np.sum(opt.x[:-1])),weights=lam.tolist())
                offers.append((coef,info))
            records.append(info)
    return offers,records
