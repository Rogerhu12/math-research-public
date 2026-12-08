"""Extract the actual smooth-metric input of the full-plane correction. No retained sphere Poisson solution is recomputed."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.spatial import Delaunay, cKDTree
from moving_whole_parent import triangles


def report(key, **data):
    print(key,json.dumps(data,allow_nan=False),flush=True)


def inner(a,b):
    return np.sum(a*b,axis=-1)


def true_transform(Q, sample, phase, sigma):
    n=len(Q)
    big=Q[:,0,1]>=0
    aa=Q[:,:,0]+1j*Q[:,:,2];bb=Q[:,:,1].astype(complex);bb[:,0]+=1
    aa[~big]=-Q[~big,:,1];aa[~big,0]+=1
    bb[~big]=Q[~big,:,0]-1j*Q[~big,:,2]
    nup=.5j*sigma*(aa+phase*bb);den=aa-phase*bb
    w=np.empty((n,6),complex);w[:,0]=nup[:,0]/den[:,0]
    for i in (1,2):w[:,i]=(nup[:,i]-w[:,0]*den[:,i])/den[:,0]
    for j,(i,k) in enumerate(((1,1),(1,2),(2,2)),3):
        w[:,j]=(nup[:,j]-w[:,0]*den[:,j]-w[:,i]*den[:,k]-w[:,k]*den[:,i])/den[:,0]
    return w


def coefficients(X,w):
    jac=np.stack([w[:,1:3].real,w[:,1:3].imag],axis=1)
    B=np.linalg.inv(jac)
    grad=np.einsum('niz,nia->naz',X[:,1:3],B)
    cov=X[:,3:]-np.einsum('ndk,njd->njk',grad,np.stack([w[:,3:].real,w[:,3:].imag],axis=2))
    h=np.empty((len(X),2,2,3));h[:,0,0]=cov[:,0];h[:,1,1]=cov[:,2];h[:,0,1]=h[:,1,0]=cov[:,1]
    d2=np.einsum('nijk,nia,njb->nabk',h,B,B)
    E=inner(grad[:,0],grad[:,0]);F=inner(grad[:,0],grad[:,1]);G=inner(grad[:,1],grad[:,1]);delta=np.linalg.norm(np.cross(grad[:,0],grad[:,1]),axis=1)
    D=E+G+2*delta;mu=(E-G+2j*F)/D
    dmu=np.empty((len(X),2),complex)
    for i in (0,1):
        de=2*inner(grad[:,0],d2[:,0,i]);dg=2*inner(grad[:,1],d2[:,1,i])
        df=inner(grad[:,0],d2[:,1,i])+inner(grad[:,1],d2[:,0,i])
        dd=(de*G+dg*E-2*F*df)/(2*delta)
        dmu[:,i]=(de-dg+2j*df-mu*(de+dg+2*dd))/D
    return mu,dmu,delta


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:
        X=z['world_six_global_rows'];Q=z['Q_six_global_rows'];P=float(z['period']);s=z['material_s'].ravel()
        pole=z['pole_six'];qp=z['Q_pole_six'];reg=z['hard_region'];mask=z['soft_mask_six_global_rows']
        useful=[k for k in z.files if any(t in k.lower() for t in ('row','region','material','wall','corner','patch','polar'))]
    nr,na=X.shape[:2];count=nr*na
    first=int(np.argmin(np.linalg.norm(pole[:,0]-X[0,:,0].mean(axis=0),axis=1)))
    I=np.r_[np.arange(count),count+first,count+1-first]
    W=np.concatenate([X.reshape(-1,6,3),pole])[I];q=np.concatenate([Q.reshape(-1,6,3),qp])[I]
    f=triangles(nr,na);area=np.zeros(len(W));all_edges={}
    for a in range(0,len(f),35000):
        v=f[a:a+35000];x=W[v,0]
        ar=.5*np.linalg.norm(np.cross(x[:,1]-x[:,0],x[:,2]-x[:,0]),axis=1)
        for k in range(3):
            np.add.at(area,v[:,k],ar/3)
            j=(k+1)%3;l=np.linalg.norm(x[:,k]-x[:,j],axis=1)
            for t in np.argpartition(l,-min(16,len(l)))[-min(16,len(l)):]:
                pair=tuple(sorted((int(v[t,k]),int(v[t,j]))));all_edges[pair]=float(l[t])
    def station(i):
        raw=int(I[i]);row=raw//na;col=raw%na
        r=dict(raw_flat=raw,xyz=W[i,0].tolist(),q=q[i,0].tolist())
        if row>=nr:r.update(pole=raw-count);return r
        h=reg[row,col] if reg.ndim>=2 and reg.shape[1]==na else reg[row]
        m=mask[row] if mask.ndim==2 else mask[row,col]
        r.update(row=row,angle=col,s=float(s[col]),hard_region=np.asarray(h).tolist(),softmask=np.ravel(m)[:3].tolist())
        r['same_angle_world_neighbor_distances']={str(dr):float(np.linalg.norm(X[row+dr,col,0]-X[row,col,0])) for dr in (-2,-1,1,2) if 0<=row+dr<nr}
        r['same_row_world_neighbor_distances']=[float(np.linalg.norm(X[row,(col+dc)%na,0]-X[row,col,0])) for dc in (-1,1)]
        return r
    top=sorted(all_edges.items(),key=lambda v:-v[1])[:8]
    edges=[dict(length=L,first=station(pair[0]),second=station(pair[1])) for pair,L in top]
    report('LARGEST_TRUE_26_PARENT_FLAT_TRIANGLE_EDGE',**edges[0],original_row_count=nr,original_angle_count=na)
    (out/'eight-largest-true-physical-edge-pairs-and-adjacent-rows.json').write_text(json.dumps(dict(edges=edges,available_keys=useful,hard_region_shape=reg.shape,soft_mask_shape=mask.shape),indent=2)+'\n')
    center=nr//2;sigma=2*np.pi/P;h=1.08;t=sigma/2
    rr=np.arange(nr);ys=X[:,0,0,1]
    cmax=np.max(abs(rr[abs(ys)<1.081]-center))
    hard=np.r_[np.repeat(abs(rr-center)<=cmax,na),False,False];ids=np.where(~hard)[0]
    phase=-1j  # audited on all original flat material nodes in 47956231243
    wc=true_transform(q[ids],ids,phase,sigma)
    muv,dm,dens=coefficients(W[ids],wc)
    v=wc[:,0];rad=t/np.sinh(sigma*h);c=t/np.tanh(sigma*h)
    dplane=area[ids]/dens;distance=np.minimum(abs(v-1j*c),abs(v+1j*c))-rad
    largest=int(np.argmax(abs(muv)))
    rec=dict(max_abs_mu=float(abs(muv[largest])),station=station(int(ids[largest])),
             pointwise_mu_plane_gradient_max=float(np.linalg.norm(dm,axis=1).max()),max_soft_disk_excess=float(distance.max()),
             plane_soft_area_from_world=float(dplane.sum()),exact_two_disk_area=float(2*np.pi*rad**2),
             disk_radius=float(rad),disk_center_abs=float(c),sample_count=len(v),
             conditional_Neumann_remainder_10=float(abs(muv[largest])**10/(1-abs(muv[largest]))*np.sqrt(np.sum(dplane*abs(muv)**2))))
    report('ACTUAL_26_PHYSICAL_BELTRAMI_INPUT',**rec)
    np.savez_compressed(out/'true-material-stations-two-disk-world-Beltrami-and-six-jet-plane-derivatives.npz',raw_flat_ids=I[ids],w=v,mu=muv,gradient=dm,area_weight=dplane,physical_area_density=dens,exact_disk_radius=rad,exact_center_abs=c,waist_period=P)
    ans={};boundary=np.exp(2j*np.pi*np.arange(2048)/2048)*rad
    for k,c0 in enumerate([1j*c,-1j*c]):
        take=abs(v-c0)<abs(v+c0);wm=v[take]
        points=np.r_[wm,c0+boundary];ms=np.r_[muv[take],np.zeros(len(boundary),complex)]
        dd=np.r_[dm[take],np.zeros((len(boundary),2),complex)]
        xy=np.stack([points.real,points.imag],axis=1)
        tri=Delaunay(xy);tree=cKDTree(xy)
        for nrad,nang in [(32,128),(64,256),(96,384)]:
            xx,ww=np.polynomial.legendre.leggauss(nrad);gridr=np.sqrt((xx+1)/2)
            phase=np.exp(2j*np.pi*(np.arange(nang)+.5)/nang)
            targets=c0+rad*(gridr[:,None]*phase).ravel()
            zs=np.stack([targets.real,targets.imag],axis=1);simp=tri.find_simplex(zs,tol=3e-10)
            if np.any(simp<0):raise ArithmeticError(('outside polar grid',k,nrad,int(np.sum(simp<0))))
            fids=tri.simplices[simp]
            trans=tri.transform[simp];uv=np.einsum('nij,nj->ni',trans[:,:2],zs-trans[:,2]);bary=np.c_[uv,1-uv.sum(axis=1)]
            mu_aff=np.sum(bary*ms[fids],axis=1)
            # Reconstruct from each actual physical jet and apply the same barycentric weights.
            mu_jet=np.sum(bary*(ms[fids]+np.einsum('nij,nij->ni',dd[fids],zs[:,None,:]-xy[fids])),axis=1)
            rr=tree.query(zs)[0];tag=f'{k}-{nrad}-{nang}'
            ans['mu_aff_'+tag]=mu_aff.reshape(nrad,nang);ans['mu_jet_'+tag]=mu_jet.reshape(nrad,nang)
            report('PLANE_INPUT_INDEPENDENT_RECONSTRUCTIONS',disk=k,nrad=nrad,nang=nang,fill_at_nodes=float(rr.max()),
                   max_difference=float(np.max(abs(mu_aff-mu_jet))),rms_difference=float(np.sqrt(np.mean(abs(mu_aff-mu_jet)**2))),
                   actual_absmax=float(abs(mu_aff).max()))
    np.savez_compressed(out/'three-exact-disk-quadratures-of-the-two-physical-Beltrami-coefficient-reconstructions.npz',**ans,disk_radius=rad,center_abs=c,waist_period=P)


if __name__=='__main__':main()
