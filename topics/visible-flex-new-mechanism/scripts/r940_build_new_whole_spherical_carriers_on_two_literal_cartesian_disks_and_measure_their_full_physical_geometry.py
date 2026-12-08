"""Build and price new whole C2 closed spheres on two fixed Cartesian material disks."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

from regular_disk_caps import CardinalDiskField, ClosedDiskCarrier
from actual_closed_waist import restored_gamma


def emit(key, **record):
    print(key,json.dumps(record,allow_nan=False),flush=True)


def unit(v):
    return v/np.linalg.norm(v,axis=-1,keepdims=True)


def cross2(a,b):
    return (np.conj(a)*b).imag


def sample_parent(z, h):
    X=z['world_six_global_rows']
    Q=z['Q_six_global_rows']
    poles=z['pole_six'];qp=z['Q_pole_six']
    P=float(z['period']);sigma=2*np.pi/P
    # Use a single northern half as the physical fit; generate the second cap by genuine equatorial reflection.
    north=np.flatnonzero(Q[:,:,0,1].mean(axis=1)>0)
    if np.any(np.diff(north)!=1):raise ArithmeticError('north rows')
    rev=Q[north[0],:,0,1].mean()>Q[north[-1],:,0,1].mean()
    if rev:north=north[::-1]
    Y=X[north];R=Q[north]
    pole=int(np.argmax(qp[:,0,1]))
    def metric_data(Y,R):
        den=1+R[...,0,1]
        zz=np.exp(sigma*h)*(R[...,0,0]+1j*R[...,0,2])/den
        dx=(np.exp(sigma*h)*(R[...,1:3,0]+1j*R[...,1:3,2])-zz[...,None]*R[...,1:3,1])/den[...,None]
        J=np.stack((dx.real,dx.imag),axis=-2)
        deriv=np.einsum('...cj,...jk->...kc',np.swapaxes(Y[...,1:3,:],-1,-2),np.linalg.inv(J))
        return zz,np.concatenate((Y[...,0:1,:],deriv),axis=-2)
    w,target=metric_data(Y,R);w0,t0=metric_data(poles[pole:pole+1],qp[pole:pole+1])
    # Lump every original material triangle's actual Cartesian-disk area to its three vertices.
    a=w[:-1];b=np.roll(a,-1,axis=1);d=w[1:];c=np.roll(d,-1,axis=1)
    ab=.5*np.abs(cross2(b-a,c-a));ad=.5*np.abs(cross2(c-a,d-a))
    weight=np.zeros_like(w.real)
    weight[:-1]+=(ab+ad+np.roll(ab,1,axis=1))/3
    weight[1:]+=(ad+np.roll(ab+ad,1,axis=1))/3
    at=.5*np.abs(cross2(np.roll(w[-1],-1)-w[-1],w0[0]-w[-1]))
    weight[-1]+=(at+np.roll(at,1))/3
    w=np.r_[w.ravel(),w0];target=np.concatenate((target.reshape(-1,3,3),t0))
    weight=np.r_[weight.ravel(),at.sum()/3]
    ok=(abs(w)<=1+1e-12)&(weight>0)
    return w[ok],target[ok],weight[ok],P


def intrinsic_geometry(W,N):
    T=W[:,1:3];G=np.einsum('nik,njk->nij',T,T)
    B=np.zeros_like(G)
    for j,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        B[:,a,b]=B[:,b,a]=np.sum(W[:,3+j]*N,axis=1)
    # Whiten the physical shape operator by both columns of the actual tangent frame.
    L=np.linalg.cholesky(G)
    Li=np.linalg.inv(L)
    kappa=np.linalg.eigvalsh(Li@B@Li.swapaxes(-1,-2))
    eig=np.linalg.eigvalsh(G)
    return kappa,eig


def world_price(carrier, stages, r):
    nr,na=stages
    rect=np.linspace(0,2*np.pi,na,endpoint=False)
    rr=np.linspace(1/nr,1,nr)
    points=(rr[:,None]*np.exp(1j*rect)).ravel()
    points=np.r_[0+0j,points]
    field=[];normal=[];cur=[];rank=[];mu=[];log_vol=[]
    for eps in (1,-1):
        parts=[];nn=[];kk=[];ee=[]
        for st in range(0,len(points),8192):
            W=carrier.evaluate(points[st:st+8192],eps)
            # The orientation of material angle relative to world x,z is measured on the exact cylinder.
            tangent=unit(np.cross(W[:,1],W[:,2]))
            N=eps*carrier.outward_sign*tangent
            k,e=intrinsic_geometry(W,N)
            parts.append(W[:,0]);nn.append(N);kk.append(k);ee.append(e)
        field.append(np.concatenate(parts));normal.append(np.concatenate(nn));cur.append(np.concatenate(kk))
        eig=np.concatenate(ee)
        rank.append(float(eig.min()))
        root=np.sqrt(eig)
        mu.append(float(np.max((root[:,1]-root[:,0])/(root[:,1]+root[:,0]))))
        met=np.log(eig[1:].reshape(nr,na,2))
        # The round conformal scale is common on a material latitude, thus cancels in this comparison.
        radial=met.mean(axis=2).mean(axis=1)
        log_vol.append(float(np.max(abs(met-radial[:,None,None]))))
    s=carrier.period*np.arange(na)/na
    g,gs,gss=carrier.gamma(s)
    co=unit(np.cross(gs,np.broadcast_to([0.,1.,0.],gs.shape)))
    if np.mean(np.sum(co*g,axis=1))<0:co*=-1
    for y in np.linspace(-carrier.h,carrier.h,33)[1:-1]:
        field.append(g+y*np.array([0,1,0]));normal.append(co)
        cur.append(np.stack((np.sum(gss*co,axis=1),np.zeros(na)),axis=1))
    X=np.concatenate(field);N=np.concatenate(normal);K=np.concatenate(cur)
    D=2*np.linalg.norm(X,axis=1).max()
    C=X-r*N;proj=np.zeros_like(C);proj[:,1]=np.clip(C[:,1],-3.16,3.16)
    sup=np.sum((C-proj)*N,axis=1)
    dl,ids=cKDTree(C).query(X+r*N,k=1,workers=-1)
    cross_row=int(np.argmin(dl))
    # Also check ordinary one-sided spheres against every physical point, in both orientations.
    tree=cKDTree(X);da=tree.query(C,workers=-1)[0];db=tree.query(X+r*N,workers=-1)[0]
    return dict(stations=len(X),diameter_centered_upper=float(D),inside_ball_diameter_upper=float(2*np.max(np.linalg.norm(C,axis=1))+2*r),
                min_gram_eigenvalue=rank,max_mu_in_cartesian_disks=mu,radial_log_metric_peak=log_vol,
                max_abs_curvature=float(np.max(abs(K))),curvature_percentiles=np.percentile(np.max(abs(K),axis=1),[50,90,99,99.9]).tolist(),
                min_capsule_support=float(sup.min()), min_ordinary_ball_clearance=float(min(da.min(),db.min())-r),
                min_opposite_ball_clearance=float(dl[cross_row]-2*r),opposite_foot_ids=[cross_row,int(ids[cross_row])])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:
        w,X,wt,P=sample_parent(z,cfg['h'])
    gamma=restored_gamma(root,P,cfg)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:
        raw=z['world_six_global_rows'];mid=raw[len(raw)//2]
        check=gamma(z['material_s'])
        errs=[float(np.max(abs(check[j]-mid[:,i]))) for j,i in enumerate((0,1,3))]
        if max(errs)>5e-9:raise ArithmeticError(('true waist material jets',errs))
        emit('LITERAL_FLAT_WAIST_ON_PARENT',slot_errors=errs,parameters=cfg['waist_parameters'])
    g,_,_=gamma(np.array([0,P/4,P/2,3*P/4]))
    first=int(np.argmax(abs(g[0])));second=int(np.argmax(abs(g[1])))
    if {first,second}!={0,2}:raise ArithmeticError(('waist mirror axes',g))
    sx=np.ones(3);sz=np.ones(3);sx[first]=-1;sz[second]=-1
    reflection=np.stack((sx,sz))
    emit('NEW_FIXED_DISK_MATERIAL_REGISTER',rows=len(w),disk_area=float(wt.sum()),max_r=float(abs(w).max()),
         waist_cardinals=g.tolist(),hemispheres='northern fit and exact equatorial reflection')
    allopts=[];best=np.inf
    for case in cfg['cases']:
        cells,pstep,reg=case
        field=CardinalDiskField(cells)
        carrier=ClosedDiskCarrier(gamma,P,cfg['h'],cfg['extension'],cfg['transition'],field)
        # Group reflected knot coefficients before every physical gate.
        carrier.fit(w,X,wt,pstep,reg,reflection)
        Cw=carrier.evaluate(np.array([1+0j]))
        nv=np.cross(Cw[0,1],Cw[0,2]);carrier.outward_sign=float(np.sign(nv@Cw[0,0]))
        err=[];de=[]
        for st in range(0,len(w),16384):
            Y=carrier.evaluate(w[st:st+16384]);target=X[st:st+16384]
            err.append(np.linalg.norm(Y[:,0]-target[:,0],axis=1))
            de.append(np.linalg.norm(Y[:,1:3]-target[:,1:3],axis=(1,2)))
        err=np.concatenate(err);de=np.concatenate(de)
        stats=world_price(carrier,cfg['mesh'],cfg['radius'])
        caseid=f'n{cells}-d{pstep:.4g}-r{reg:.4g}'
        result=dict(case=caseid,actual_world_max=float(err.max()), actual_world_RMS=float(np.sqrt(wt@(err**2)/wt.sum())),
                    actual_gradient_RMS=float(np.sqrt(wt@(de**2)/wt.sum())),pole_six=carrier.evaluate(np.array([0j]))[0].tolist(),**stats)
        allopts.append(result);emit('COMPLETE_C2_TWO_DISK_FIELD_WITH_RIGID_WAIST',**result)
        key=max(0.,result['max_abs_curvature']-1/cfg['radius'])+max(0.,result['inside_ball_diameter_upper']-9.62)+max(0.,-result['min_capsule_support'])
        if np.isfinite(key) and key<best:
            best=key
            nr,na=cfg['mesh'];rg=np.linspace(1/nr,1,nr);phi=2*np.pi*np.arange(na)/na
            pp=np.r_[0j,(rg[:,None]*np.exp(1j*phi)).ravel()]
            top=np.concatenate([carrier.evaluate(pp[j:j+8192]) for j in range(0,len(pp),8192)])
            s=P*np.arange(na)/na
            gg,gt,gtt=gamma(s)
            np.savez_compressed(out/'best-complete-C2-disk-and-cylinder-six-jets.npz',z=pp,north_six=top,
                south_six=top*np.array([1,-1,1]),north_outward_sign=carrier.outward_sign,
                radius=rg,angle=phi,waist_material_s=s,waist_X=gg,waist_T=gt,waist_second=gtt,
                coefficients=field.coefficients,cells=cells,case=caseid,h=carrier.h,
                extension=carrier.extension,transition=carrier.transition,period=P)
            small=np.array([.12+.19j,.33-.67j,.51-.32j,.03+.34j,.959+.04j])
            audit=carrier.evaluate(small)
            errors=[]
            for j,unit_dir in enumerate((1,1j)):
                hh=8e-7
                hi=carrier.evaluate(small+hh*unit_dir);lo=carrier.evaluate(small-hh*unit_dir)
                for v,expected in ((0,1+j),(1,3+j),(2,4+j)):
                    aa=(hi[:,v]-lo[:,v])/(2*hh)
                    errors.append(float(np.max(abs(aa-audit[:,expected])/(1+abs(audit[:,expected])))))
            if max(errors)>3e-4:raise ArithmeticError(('disk Cartesian first/second jets',errors))
            emit('TWO_DISK_CARTESIAN_JETS_INDEPENDENT_DIFFERENCES',case=caseid,max_relative=errors)
        np.savez_compressed(out/(caseid+'-registered-cartesian-cubic-cap.npz'),coefficients=field.coefficients,period=P,
            h=carrier.h,extension=carrier.extension,transition=carrier.transition,outward_sign=carrier.outward_sign,
            reflections=reflection,waist_parameters=np.array(cfg['waist_parameters']),cells=cells)
    (out/'new-fixed-disk-whole-sphere-prices.json').write_text(json.dumps(allopts,indent=2)+'\n')


if __name__=='__main__':
    main()
