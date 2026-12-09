"""Recover full true material two-jets at the same positively registered torus labels through every stroke phase."""
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from canonical_joint_normal import material,report
from coupled_physical_world import CoupledPhysicalWorld
from certified_material_atlas import cubic,values,registered_fixed
from shared_covector import signed


def map_second(c,z):
    n,m=c.shape[:2]
    f=z*np.array([n,m]);ij=np.floor(f).astype(int);h=f-ij
    a,ax=cubic(h[:,0]);b,by=cubic(h[:,1])
    axx=np.column_stack((1-h[:,0],3*h[:,0]-2,1-3*h[:,0],h[:,0]))
    byy=np.column_stack((1-h[:,1],3*h[:,1]-2,1-3*h[:,1],h[:,1]))
    D2=np.zeros((len(z),2,2,2))
    for i in range(4):
        for j in range(4):
            q=c[(ij[:,0]+i-1)%n,(ij[:,1]+j-1)%m]
            D2[:,:,0,0]+=(n*n*axx[:,i]*b[:,j])[:,None]*q
            D2[:,:,0,1]+=(n*m*ax[:,i]*by[:,j])[:,None]*q
            D2[:,:,1,1]+=(m*m*a[:,i]*byy[:,j])[:,None]*q
    D2[:,:,1,0]=D2[:,:,0,1]
    return D2


def jets(source,t,C,b,z):
    raw=registered_fixed(C,z-b);W=source.jets(t,raw)
    u,D=values(C,raw);inv=np.linalg.inv(D);DD=map_second(C,raw)
    T=np.einsum('pai,pad->pid',inv,W[:,1:3])
    DDw=W[:,[3,4,4,5]].reshape(-1,2,2,3)-np.einsum('pcab,pcd->pabd',DD,T)
    hess=np.einsum('pai,pbj,pabd->pijd',inv,inv,DDw,optimize=True)
    out=np.concatenate([W[:,:1],T,hess[:,(0,0,1),(0,1,1)]],axis=1)
    w1=np.einsum('pca,pcd->pad',D,T)
    w2=np.einsum('pca,peb,pced->pabd',D,D,hess)+np.einsum('pcab,pcd->pabd',DD,T)
    err=max(np.max(abs(W[:,1:3]-w1)),np.max(abs(W[:,3:]-w2[:,(0,0,1),(0,1,1)])))
    return out,raw,float(err),float(np.max(abs(u+b-z)))


def contact(W,r):
    X=W[:,0];N=np.cross(W[:,1],W[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
    G=W[:,1:3]@W[:,1:3].transpose(0,2,1)
    Q=np.linalg.inv(np.linalg.cholesky(G))
    B=np.einsum('pijd,pd->pij',W[:,[3,4,4,5]].reshape(-1,2,2,3),N)
    K=np.linalg.eigvalsh(Q@B@Q.transpose(0,2,1));f=r*np.max(abs(K),axis=1)
    tree=cKDTree(X);pairs=[];vals=[]
    for sg in (-1.,1.):
        _,ix=tree.query(X+sg*r*N,k=10)
        rows=np.broadcast_to(np.arange(len(X))[:,None],ix.shape)
        d=X[ix]-X[:,None];ds=np.sum(d*d,axis=2)
        rat=2*r*sg*np.sum(N[:,None]*d,axis=2)/np.maximum(ds,1e-20)
        rat[rows==ix]=-np.inf
        col=np.argmax(rat,axis=1);rr=np.arange(len(X));v=rat[rr,col]
        jj=np.argsort(-v)[:90]
        pairs.extend(np.c_[jj,ix[jj,col[jj]],np.full(len(jj),int(sg))])
        vals.extend(v[jj])
    return f,np.array(pairs,dtype=int),np.array(vals)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    a=np.load(p/'whole-positive-bicubic-harmonic-registration-of-the-physical-returned-torus.npz')
    baseline=np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz')
    H=baseline['H'];area=float(baseline['area']);Li=np.linalg.inv(np.linalg.cholesky(np.linalg.inv(H)))
    C=a['integer_control']*(float(a['fraction'][0])/float(a['fraction'][1]*a['denominator']))
    src=CoupledPhysicalWorld(p,'verified_endpoint_compensation')
    valid=a['endpoint_test'];valid=valid[valid[:,2:].min(axis=1)>.30005]
    if not len(valid):raise ArithmeticError('an actual two-sign macro witness is required')
    fpath=p/'common-density-in-the-positive-actual-torus-harmonic-atlas.npz'
    if fpath.is_file():
        fit=np.load(fpath);shift=fit['translation'].copy();rh=valid[np.argmin(np.linalg.norm(valid[:,:2]-shift[-1],axis=1))]
        if np.linalg.norm(rh[:2]-shift[-1])>1e-11:raise AssertionError('different terminal origin')
    else:
        shift=a['translation'].copy();rh=valid[np.argmax(valid[:,2:].min(axis=1))]
        shift[-1]=rh[:2]
    marked=np.unique(np.concatenate([np.asarray(x['labels'],dtype=int) for x in src.model.measures]))
    marks=src.model.registered[marked];q0=src.model.chart(0.,marks)[0]
    z0=values(C[0],q0)[0]+shift[0];shape=(43,57)
    z=np.vstack([material(shape,.293),z0])
    ts=a['times'];W=[];raw=[];bounds=[];ev=[];pairs=[];ball=[];focus=[];lo=[];hi=[]
    radius=float(np.nextafter(2.63482161375/10.,np.inf))
    for i,t in enumerate(ts):
        jet,q,replay,er=jets(src,t,C[i],shift[i],z)
        W.append(jet);raw.append(q)
        T=jet[:,1:3];G=T@T.transpose(0,2,1);lam=np.linalg.eigvalsh(Li@G@Li.T)
        f,b,v=contact(jet,radius);lo.append(lam[:,0]);hi.append(lam[:,1])
        focus.append(f);pairs.append(b);ball.append(v)
        bounds.append((replay,er));ev.append(float(np.max((lam[:,1]-lam[:,0])/(lam[:,1]+lam[:,0]))))
    W=np.array(W);lo=np.array(lo);hi=np.array(hi);U=hi.max(axis=0);L=lo.min(axis=0)
    N=int(np.prod(shape));efree=float(np.max((U-L)/(U+L)))
    ea=float(U[:N].mean()/area-1.);eb=float(1-L[:N].mean()/area);e=max(efree,ea,eb)
    low=U/(1+e);high=L/(1-e);span=high[:N].mean()-low[:N].mean()
    tclip=(area-low[:N].mean())/max(span,1e-30);common=low+np.clip(tclip,0.,1.)*(high-low)
    m=[]
    for x in src.model.measures:
        rr=dict(x);rr['labels']=np.searchsorted(marked,np.asarray(rr['labels'],int));m.append(rr)
    sig=np.asarray(signed(W[0,N:,0],W[-1,N:,0],m))/float(2.63482161374534)
    if np.min(sig)<.30004 or np.max(abs(sig-rh[2:]))>2e-8:raise AssertionError(('changed material markers',sig,rh))
    np.savez_compressed(out/'same-label-full-physical-two-jets-in-the-positive-harmonic-atlas-of-the-torus.npz',
        times=ts,site=z,grid_shape=shape,shift=shift,jets=W,raw=raw,H=H,area=area,radius=radius,
        signed=sig,marked_indices=marked,contact_pairs=pairs,contact_values=ball,focal=focus,free_density=common)
    obj=dict(times=len(ts),sites=len(z),mark_count=len(marked),endpoint_signed=sig.tolist(),
        max_raw_two_jet_recomposition=np.max(bounds,axis=0).tolist(),full_fixed_chart_density_station_lower=efree,
        area_lower_constraints=[ea,eb],any_density_with_discrete_total_area=e,
        attained_on_this_complete_table=float(max(np.max(hi/common-1),np.max(1-lo/common))),
        largest_single_phase_point_anisotropy=max(ev),focal_peak=float(np.max(focus)),ball_peak=float(np.max(ball)))
    report(out,'common-harmonic-material-labels-and-the-entire-six-jet-spectrum-of-the-actual-torus.json',obj)
    print('all measured torus jets in one marked chart with both physical motions preserved',obj,flush=True)


if __name__=='__main__':main()
