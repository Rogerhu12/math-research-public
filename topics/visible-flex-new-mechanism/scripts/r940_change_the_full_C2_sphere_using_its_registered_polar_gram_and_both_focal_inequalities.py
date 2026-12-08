"""Optimize the true registered Gram tensor and full-cap focal excess on the same complete physical sphere."""
from pathlib import Path
import json,sys
import numpy as np
import clarabel
from scipy import sparse

from registered_full_jacobian import derive,frames
from registered_seat import Register
from whole_ray_connector import Ring,trace
from joined_material import member
from geodesic_step import sphere_controls
from focal_exchange import bank,focal_rows


def solve_shape(sc,g,G,focal,ge,weight):
    nv=len(sc);S=g.copy();S[:,:,0]-=1;S[:,:,2]-=1
    norm=np.linalg.norm(S,axis=2).ravel()
    sel=np.unique(np.r_[np.arange(0,len(norm),3),np.argsort(norm)[-320:]])
    M=G.reshape(-1,3,nv)[sel].reshape(-1,nv)*sc/np.sqrt(len(sel));f=S.reshape(-1,3)[sel].ravel()/np.sqrt(len(sel))
    vals=g.reshape(-1,3)
    gram=np.stack([vals[:,0],vals[:,1]/np.sqrt(2),vals[:,1]/np.sqrt(2),vals[:,2]],axis=-1).reshape(-1,2,2)
    v,V=np.linalg.eigh(gram);ev=np.log(v)
    cut=np.unique(np.r_[np.argsort(abs(ev).ravel())[-570:],np.arange(0,ev.size,43)])
    i,h=np.unravel_index(cut,ev.shape);u=V[i,:,h]
    cf=np.stack([u[:,0]**2,np.sqrt(2)*u[:,0]*u[:,1],u[:,1]**2],axis=1)
    GM=np.einsum('ij,ijv->iv',cf,G.reshape(-1,3,nv)[i]);GM*=np.sign(ev[i,h])[:,None]/v[i,h,None]
    E=np.abs(ev[i,h]);nf=len(ge);ng=len(E)
    P=sparse.block_diag((sparse.csc_matrix(M.T@M+3e-7*np.eye(nv)),sparse.diags([weight,1.8])),format='csc')
    A=sparse.csc_matrix(np.r_[np.c_[focal*sc,-np.ones(nf),np.zeros(nf)],np.c_[GM*sc,np.zeros(ng),-np.ones(ng)],
                              np.c_[np.zeros((2,nv)),-np.eye(2)]])
    rhs=np.r_[-ge,-E,0.,0.]
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_iter=120
    opts.tol_feas=opts.tol_gap_abs=opts.tol_gap_rel=2e-8
    sol=clarabel.DefaultSolver(sparse.triu(P).tocsc(),np.r_[M.T@f,0.,0.],A,rhs,[clarabel.NonnegativeConeT(len(rhs))],opts).solve()
    if sol.x is None:return None
    dv=np.asarray(sol.x);err=float((A@dv-rhs).max())
    if err>2e-6:return None
    return (sc*dv[:-2]).reshape(-1,3),dict(status=str(sol.status),predicted=dv[-2:].tolist(),residual=err)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    def read(name):
        with np.load(member(root/str(cfg['parent_archive']),name)) as f:return {k:f[k] for k in f}
    data=read(cfg['parent_member']);cap=read('new-physical-disk-complete-geodesic-jacobi-fields.npz')
    ann=read('complete-polar-to-equatorial-rays-in-the-actual-annulus-192.npz')
    with np.load(member(root/str(cfg['registration_archive']),'registered-polar-metric-and-seated-longitude.npz')) as f:starts=f['starts']
    R=Ring(data,root,4096);R.initialize_chart(root);W=R.W;A0=np.asarray(cfg['actual_support_diagonal'])
    contacts,geo=bank(W,data,4096,A0)
    x=np.unique(np.r_[np.linspace(.14,5.85,37),np.linspace(3.45,5.30,19),6.,6.1,6.3,6.5])
    def price(n,steps,rs,grid):
        report,cc=W.trace(n,steps)
        if report['complete']!=n:return None
        er,aa=trace(R,cc,rs,1);re=Register(R,cc,aa,grid)
        new=re.measure(*starts)
        if new is None:return None
        return re,new[0],cc,aa
    history=[];trials=[]
    for it in range(cfg['iterations']):
        z0=W.delta.copy();g,G=derive(R,cap,ann,x,starts)
        base=Register(R,cap,ann,1031).measure(*starts)[0]
        A,e=focal_rows(W,contacts);_,_,sc=sphere_controls(W,data)
        print('BASE_REGISTERED_METRIC_AND_REAL_FOCAL',it+1,json.dumps(dict(metric=base,geometry=geo,contacts=len(contacts))),flush=True)
        if it==0:
            d=np.random.default_rng(94).normal(size=len(sc))*sc;d/=np.linalg.norm(d);ff=[]
            for sign in (1,-1):
                W.delta=z0+sign*.00025*d.reshape(-1,3);re,_,_,_=price(192,768,256,64)
                ff.append(frames(R,re,x,starts)[0])
            W.delta=z0.copy();true=(ff[0]-ff[1])/.0005;approx=G@d
            def norms(v):return np.sqrt(np.mean(v*v,axis=(0,1))).tolist()
            print('SIGNED_COMPLETE_REGISTERED_THREE_TENSOR_DERIVATIVES',json.dumps(dict(observed=norms(true),predicted=norms(approx),difference=norms(true-approx))),flush=True)
        cand=[];seen=[]
        for ww in (.8,5.,18.):
            sol=solve_shape(sc,g,G,A,e,ww)
            if sol is None:seen.append(dict(weight=ww,reason='finite cone witness unavailable'));continue
            dz,info=sol
            for factor in (.8,.4,.2,.1,.05):
                W.delta=z0+factor*dz
                _,gg=bank(W,data,256,A0)
                if gg['twice_radius']>=9.61 or gg['area_min']<=.35 or gg['support'][0]<.008:
                    seen.append(dict(weight=ww,factor=factor,reason='support, rank or diameter',support=gg['support'][0],diameter=gg['twice_radius']));continue
                try:r=price(96,384,96,220)
                except (ValueError,ArithmeticError):r=None
                if r is None:seen.append(dict(weight=ww,factor=factor,reason='ray or chart'));continue
                m=r[1]['fixed']
                row=dict(weight=ww,factor=factor,peak=m['log'],rms=m['rms'],curvature=gg['curvature'],support=gg['support'][0],cone=info)
                seen.append(row)
                if m['log']>=base['fixed']['log']+.003 or gg['curvature']>=geo['curvature']+.005:continue
                key=m['log']/base['fixed']['log']+.65*max(0.,.955*gg['curvature']-1)/max(.025,.955*geo['curvature']-1)
                cand.append((key,W.delta.copy(),row))
        trials.append(seen)
        print('ACTUAL_REGISTERED_TRIALS_WITH_COMPLETE_PHYSICAL_GATES',it+1,json.dumps(seen),flush=True)
        accepted=False
        for _,zz,row in sorted(cand,key=lambda q:q[0])[:6]:
            W.delta=zz;contacts1,gg=bank(W,data,4096,A0)
            if gg['curvature']>=geo['curvature'] or gg['support'][0]<.008 or gg['twice_radius']>=9.61:continue
            r=price(192,768,256,1031)
            if r is None:continue
            re,st,cf,af=r
            if st['fixed']['log']>=base['fixed']['log'] or st['fixed']['rms']>=base['fixed']['rms']:continue
            item=dict(iteration=it+1,registered=st,physical=gg,choice=row)
            print('TRUE_REGISTERED_COMPLETE_EQUATOR_AND_FOCAL_STEP',json.dumps(item),flush=True)
            data['new_ray_world_coefficients']=W.delta.copy()
            np.savez_compressed(out/cfg['parent_member'],**data)
            np.savez_compressed(out/'new-physical-disk-complete-geodesic-jacobi-fields.npz',**cf)
            np.savez_compressed(out/'complete-polar-to-equatorial-rays-in-the-actual-annulus-192.npz',**af)
            cap,ann,contacts,geo=cf,af,contacts1,gg;history.append(item);accepted=True;break
        if not accepted:W.delta=z0;print('REGISTERED_FINITE_CLASS_NO_SIMULTANEOUS_STEP',it+1,flush=True);break
    if history:
        r=price(320,1152,384,1250)
        if r is not None:print('INDEPENDENT_FINAL_REGISTERED_320_RAY_CHECK',json.dumps(r[1]),flush=True)
    (out/'registered-full-three-tensor-and-world-shape-history.json').write_text(json.dumps(dict(accepted=history,trials=trials)))


if __name__=='__main__':main()
