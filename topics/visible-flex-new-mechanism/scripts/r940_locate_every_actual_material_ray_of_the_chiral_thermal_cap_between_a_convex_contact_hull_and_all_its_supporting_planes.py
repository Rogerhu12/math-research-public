"""Enclose each spatial material ray between inner contact hulls and outer supporting planes, and solve the marked disk energies on the resulting meshes."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.spatial import ConvexHull,cKDTree
from r940_evaluate_the_continuum_thermal_rolling_body_on_the_complete_chiral_parabolic_disk import Thermal,IntegralClock,Isothermal,sphere,TAU
from r940_invert_the_actual_spherical_normal_donors_on_independent_regular_spatial_polar_disks import union
from r940_recover_a_smooth_positive_material_chart_from_two_full_disk_elliptic_maps_of_the_attained_fourteenth_polar_cap import LocalMap
from r940_change_the_actual_chiral_spatial_reciprocal_radius_and_positive_material_clock_with_the_complete_metric import sphere_fields
from r940_change_the_real_fourteenth_spatial_cap_by_the_complete_marked_dirichlet_spectrum_and_price_its_unknown_poles import DiskEnergy,frames

def support(S,n,donor):
    phi=np.arctan2(n[:,1],n[:,0]);v=np.arcsin(np.clip(n[:,2],-1,1));b=S.boundary(phi);inside=v>=b['b']
    X=np.zeros_like(n);R=np.zeros_like(n);_,E,F=sphere(phi,v)
    def choose(ids):return {k:(z[:,ids] if k in ('C','Xphi') else z[ids]) for k,z in b.items() if isinstance(z,np.ndarray)}
    up=np.flatnonzero(inside)
    if len(up):
        su=choose(up);X[up],_,R[up],_,_=S.world(phi[up],v[up]-su['b'],su)
    lower=np.flatnonzero(~inside)
    for k in range(0,len(lower),80):
        j=lower[k:k+80];nn=n[j]
        pr=nn@S.scan.T;peaks=(pr>=np.roll(pr,1,axis=1))&(pr>=np.roll(pr,-1,axis=1))&(pr>=pr.max(axis=1,keepdims=True)-2e-6)
        ii,kk=np.where(peaks);u=S.scan_u[kk].copy();step=TAU/len(S.scan_u)
        for _ in range(7):
            y,yp,ypp=S.centers(u);g=np.sum(yp*nn[ii],axis=1);h=-np.sum(ypp*nn[ii],axis=1);u+=np.clip(g/np.maximum(h,1e-10),-step,step)
        y=S.center_positions(u);p=np.sum(y*nn[ii],axis=1)
        for m in range(len(j)):
            ix=np.flatnonzero(ii==m);jj=ix[np.argmax(p[ix])];X[j[m]]=y[jj]+S.r0*nn[m]
    if donor is not None:X,R=union(X,n,R,np.stack((E,F),axis=1),donor)
    return X

def sphere_seed(number):
    j=np.arange(number);z=1-2*(j+.5)/number;a=j*np.pi*(3-np.sqrt(5));v=np.sqrt(1-z*z)
    return np.stack((v*np.cos(a),v*np.sin(a),z),axis=1)

def facet_price(norm,h,w):
    out=np.empty(len(w));index=np.empty(len(w),int)
    for k in range(0,len(w),64):
        v=w[k:k+64];dot=v@norm.T;value=h[None,:]/np.maximum(dot,1e-28);i=np.argmin(value,axis=1)
        index[k:k+len(v)]=i;out[k:k+len(v)]=value[np.arange(len(v)),i]
    return out,index

def grids(C,conf):
    allw=[];tabs=[]
    for nr,n,off in conf:
        angle=(np.arange(n)+off)*TAU/n
        ss=np.r_[np.repeat(np.arange(nr)*C.L/nr,n),C.L];u=np.r_[np.tile(angle,nr),0.]
        a=C.angles(ss,u)[0];v=C.latitude(ss,a)[0];w=sphere(a,v)[0]
        # Rim positions are prescribed by the port. The continuous material map fixes them.
        rim=C.S.X(angle);ray=rim-C.O;w[:n]=ray/np.linalg.norm(ray,axis=1)[:,None];w[-1]=[0,0,1]
        faces=[]
        for i in range(nr):
            for j in range(n):
                J=i*n+j;K=i*n+(j+1)%n
                faces.extend([(J,K,nr*n)] if i+1==nr else [(J,K,K+n),(J,K+n,J+n)])
        tabs.append(dict(w=w,ss=ss,u=u,angle=angle,faces=np.array(faces,int),n=n));allw.append(w)
    return tabs,np.vstack(allw)

def bracket(S,C,donor,w,cfg):
    n=sphere_seed(cfg['normal_seeds']);a=np.arange(769)*TAU/769;rim=S.curve(a)[2][0];n=np.vstack((n,rim))
    P=support(S,n,donor)-C.O;hist=[];gap0=1e9
    for it in range(cfg['hull_steps']+1):
        hull=ConvexHull(P);nf=hull.equations[:,:3];h=-hull.equations[:,3]
        assert h.min()>0, 'ray origin is outside the inner convex hull'
        lower,il=facet_price(nf,h,w);ss=np.sum(n*P,axis=1);assert ss.min()>0
        upper,iu=facet_price(n,ss,w);err=upper-lower
        if err.min()<-1e-7:raise ArithmeticError('inner contact convex hull protrudes through a sampled support plane: '+str(err.min()))
        row=[len(P),float(err.max()),float(np.median(err)),float(err.min()),int((err>cfg['gap_eps']).sum())]
        hist.append(row)
        if it%5==0 or it==cfg['hull_steps']:print(json.dumps(dict(iteration=it,donor=bool(donor),inner_outer_support_prices=row)),flush=True)
        if not row[-1] or it==cfg['hull_steps']:break
        kk=np.flatnonzero(err>cfg['gap_eps']);kk=kk[np.argsort(err[kk])[::-1]]
        if len(kk)>cfg['targets_per_round']:kk=kk[:cfg['targets_per_round']]
        add=nf[np.unique(il[kk])];tr=cKDTree(n);dist=tr.query(add)[0];add=add[dist>2e-11]
        if not len(add):break
        n=np.vstack((n,add));P=np.vstack((P,support(S,add,donor)-C.O))
    check=-1.
    # Inner and outer surfaces must at least be mutually consistent at the actually observed support samples.
    for i in range(0,len(n),128):
        check=max(check,float((n[i:i+128]@P.T-ss[i:i+128,None]).max()))
    return lower,upper,n[iu],hist,check,n,P

def price(tab,lo,hi,S,C,x,layers,I,gamma):
    w,ss,u,n=tab['w'],tab['ss'],tab['u'],tab['n'];face=tab['faces'];angle=tab['angle']
    a=np.arctan2(w[:,1],w[:,0]);v=np.arcsin(np.clip(w[:,2],-1,1));inc=gamma*(sphere_fields(a,v,C)[:,0]@x[:63])
    assert min((1+lo*inc).min(),(1+hi*inc).min())>0
    rho0=lo/(1+lo*inc);rho1=hi/(1+hi*inc);r=(rho0+rho1)/2
    X=C.O+r[:,None]*w;rim=S.X(angle);direct=np.linalg.norm(rim-C.O,axis=1)
    if np.max(np.maximum(rho0[:n]-direct,direct-rho1[:n]))>2e-7:raise ArithmeticError('prescribed rim lies outside its priced interval')
    X[:n]=rim;disk=DiskEnergy(face,np.arange(n),frames(angle,6));E,_=disk.solve(X)
    flat=np.vstack([(1-ss/C.L)[:,None]*np.c_[np.cos(u),np.sin(u)]])
    Z,_=disk.solve(flat);vv=eigh(E,Z,eigvals_only=True)
    # Measured affine element metric in the actual retained material clock. The conformal factor varies across elements.
    nr=(len(ss)-1)//n;qq=np.empty((len(ss),2));J=np.zeros((len(ss),2,2));ix=ss<C.L
    qq[ix],J[ix]=I.data(ss[ix],u[ix],x,C);qq[~ix]=0.
    for cf in layers:qq,J=LocalMap(.21).apply(qq,J,cf)
    d=qq[face[:,1:]]-qq[face[:,:1]];f=X[face[:,1:]]-X[face[:,:1]];det=np.linalg.det(d)
    if np.abs(det).min()<1e-16 or det.min()*det.max()<0:raise ArithmeticError('folded affine material elements')
    lin=np.linalg.solve(d,f);g=lin@lin.transpose(0,2,1)/I.k(np.minimum(1,np.linalg.norm(qq[face].mean(axis=1),axis=1)))[:,None,None]**2
    ev=np.linalg.eigvalsh(g)
    return dict(nodes=len(X),min_spectral=float(ev[:,0].min()),max_spectral=float(ev[:,1].max()),boundary_energy=[float(vv[0]),float(vv[-1])],
        first_pair=(np.pi*E[:2,:2]).tolist(),max_discrete_D=float(2*np.linalg.norm(X,axis=1).max()),
        max_radial_spread=float((rho1-rho0).max()),target_det_range=[float(det.min()),float(det.max())]),X,qq

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def file(n):return next(p.rglob(n))
    rawfile=file('true-horizontal-maximum-test-binary-spline-input.npz');assert hashlib.sha256(rawfile.read_bytes()).hexdigest()=='0975d1ef696d58a6f07664f08fea363ef5600ac3f6b801fb48c97207f50a73f1'
    state=np.load(file('complete-physical-dirichlet-cap-and-invertible-material-chart.npz'));x=state['x'];layers=state['layers']
    S=Thermal(np.load(file('actual-chiral-parabolic-port-for-the-positive-disk.npz')),np.load(file('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')),cfg)
    S.freeze(np.load(rawfile),1,cfg['thermal_peak'],cfg['thermal_width']);C=IntegralClock(S,{**cfg,'velocity_width':.08});I=Isothermal(C.L,x[147:].reshape(-1,3))
    tabs,w=grids(C,cfg['spatial_target_grids']);results=[]
    for ds,donor in enumerate([None,[1.35,.36,.145,.02,0.]]):
        lo,hi,norm,hist,check,nn,pts=bracket(S,C,donor,w,cfg);i=0
        np.savez_compressed(out/f'support-and-contact-pool-{ds}.npz',support_normals=nn,contact_points=pts+C.O,targets=w,origin=C.O,history=np.array(hist),raw_sha='0975d1ef696d58a6f07664f08fea363ef5600ac3f6b801fb48c97207f50a73f1')
        for gi,tab in enumerate(tabs):
            j=i+len(tab['u'])
            for g in (0.,1.):
                a,X,q=price(tab,lo[i:j],hi[i:j],S,C,x,layers,I,g)
                a.update(shape=ds,grid=gi,physical_scale=g,hull_history=hist,sample_violation=check);results.append(a)
                print(json.dumps({k:v for k,v in a.items() if k!='hull_history'}),flush=True)
                np.savez_compressed(out/f'spatial-thermal-cap-{ds}-{gi}-{int(g)}.npz',positions=X,material=q,faces=tab['faces'],r_lower=lo[i:j],r_upper=hi[i:j],normal=norm[i:j],s=tab['ss'],u=tab['u'])
            i=j
        (out/'complete-spatial-ray-prices.json').write_text(json.dumps(results))
if __name__=='__main__':main()
