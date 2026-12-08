"""Position-space area, period-energy, and rolling diagnostics for the same
five-step movie and its new uniformly area-normalized physical images."""
import gc,json,pathlib
import numpy as np
import scipy.sparse.linalg as sla
import scipy.signal
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist
import r940_relabel_the_five_step_physical_torus_by_local_periodic_fields_under_all_time_relative_spectral_constraints as reg
def data(scene,h,n,m):
    s,u=reg.grid(n,m,scene.L)
    return np.concatenate([scene.six(h,s[k:k+3072],u[k:k+3072]) for k in range(0,len(s),3072)]).reshape(n,m,6,3)
def geometry(W,L):
    t=W[:,:,1:3,:].copy()
    t[:,:,0]*=L;t[:,:,1]*=2*np.pi
    G=t@t.swapaxes(-1,-2);d=np.linalg.norm(np.cross(t[:,:,0],t[:,:,1]),axis=-1)
    return d.mean(),G,d[:,:,None,None]*np.linalg.inv(G)
def waves(n,m):
    return 2j*np.pi*np.fft.fftfreq(n)*n,2j*np.pi*np.fft.fftfreq(m)*m
def gradient(v,k,l):
    z=np.fft.fft2(v)
    return np.stack([np.fft.ifft2(k[:,None]*z).real,np.fft.ifft2(l[None,:]*z).real],axis=-1)
def minusdiv(t,k,l):
    return -np.fft.ifft2(k[:,None]*np.fft.fft2(t[:,:,0])+l[None,:]*np.fft.fft2(t[:,:,1])).real
def hodge(C):
    n,m=C.shape[:2];k,l=waves(n,m)
    def mv(v):
        f=v.reshape(n,m);g=gradient(f,k,l)
        return (minusdiv(np.einsum('...ij,...j->...i',C,g),k,l)+f.mean()).ravel()
    mean=C.mean((0,1))
    kk,ll=np.meshgrid(k.imag,l.imag,indexing='ij')
    M=mean[0,0]*kk**2+2*mean[0,1]*kk*ll+mean[1,1]*ll**2;M[0,0]=1.
    def pre(v):return np.fft.ifft2(np.fft.fft2(v.reshape(n,m))/M).real.ravel()
    S=sla.LinearOperator((n*m,n*m),matvec=mv,dtype=float);P=sla.LinearOperator(S.shape,matvec=pre,dtype=float)
    U=[];res=[]
    for j in range(2):
        b=-minusdiv(C[:,:,:,j],k,l).ravel();x,status=sla.cg(S,b,M=P,rtol=2e-11,atol=1e-13,maxiter=950)
        U.append(x.reshape(n,m));res.append([int(status),float(np.linalg.norm(mv(x)-b)/max(1,np.linalg.norm(b)))])
    return np.stack(U),res
def evaluate(U,C):
    n,m=C.shape[:2];k,l=waves(n,m)
    P=np.stack([scipy.signal.resample(scipy.signal.resample(q,n,axis=0),m,axis=1) for q in U])
    fields=np.stack([gradient(v,k,l) for v in P],axis=-1)+np.eye(2)
    E=(fields.swapaxes(-1,-2)@C@fields).mean((0,1))
    return E
def gen(a,b):
    I=np.linalg.inv(np.linalg.cholesky(b))
    return np.linalg.eigvalsh(I@a@I.swapaxes(-1,-2))
def main():
    z=np.load(next(pathlib.Path('.').rglob('repaired-whole-torus-after-strict-localized-world-fields.npz')))
    P=reg.pa.bsh.prep(384,12288);scene=reg.Scene(z,P);L=P[3];hs=np.linspace(0,.7,29)
    coarse=(79,31);fine=(153,57);Es=[];areas=[];allg=[];roll=[];marked=[];span=[];energy=[];hpot=[]
    for j,h in enumerate(hs):
        W=data(scene,h,*coarse);ar,G,C=geometry(W,L)
        U,res=hodge(C);Ec=evaluate(U,C)
        W=data(scene,h,*fine);af,G,C=geometry(W,L);Ef=evaluate(U,C)
        Es.append(Ef);areas.append(af);allg.append(G.astype(np.float32))
        t=W[:,:,1:3].reshape(-1,2,3);X=W[:,:,0,:].reshape(-1,3)
        n=np.cross(t[:,1],t[:,0]);n/=np.linalg.norm(n,axis=1)[:,None]
        acc=np.einsum('pij,pj->pi',W[:,:,3:].reshape(-1,3,3),n)
        II=acc[:,[0,1,1,2]].reshape(-1,2,2)
        cr=float(1/np.max(abs(gen(II,t@t.swapaxes(-1,-2)))))
        rads,_=reg.world.collect_balls(X,n)
        roll.append([cr,*rads])
        marks=scene.six(h,np.array([L/8,5*L/8]),np.zeros(2))[:,0]
        marked.append(np.linalg.norm(marks[0]-marks[1]))
        pts=X[ConvexHull(X).vertices];span.append(float(pdist(pts).max()))
        hpot.append(U)
        energy.append(dict(phase=float(h),area_coarse=ar,area_fine=af,coarse_E=Ec.tolist(),fine_E=Ef.tolist(),
                           det_range=[float(np.linalg.det(Ec)),float(np.linalg.det(Ef))],linear_residuals=res))
        print('PERIOD',j,af,np.linalg.det(Ef),flush=True)
    Es=np.array(Es);areas=np.array(areas);ag=np.array(allg,dtype=float);del allg
    fac=np.sqrt(areas[0]/areas);rad=fac[:,None]*np.asarray(roll);ds=fac*np.array(span);mr=fac*np.array(marked)
    raw=np.array([gen(g,ag[0]) for g in ag]);normalized=raw*fac[:,None,None,None]**2
    ell=[]
    for j,E in enumerate(Es):
        rawlo=gen(E/np.linalg.det(E),Es[0])[-1];rawhi=gen(Es[0]/np.linalg.det(Es[0]),E)[-1];ell.append(max(rawlo,rawhi))
    cap=max(1.,max(ell));eps=(cap-1)/(cap+1);intr=(areas.max()-areas.min())/(areas.max()+areas.min())
    np.savez_compressed('area-normalized-physical-torus-and-period-witnesses.npz',phase=hs,area=areas,scale=fac,
                        tangent_energy=Es,all_real_period_potentials=np.asarray(hpot),raw_radii=roll,
                        rescaled_radii=rad,registered_chords=marked,rescaled_chords=mr,diameter=span,rescaled_diameter=ds)
    out=dict(layouts=[coarse,fine],period_energy=energy,area_range=[float(areas.min()),float(areas.max())],
             scale_range=[float(fac.min()),float(fac.max())],quadrature_area_defect=intr,
             quadrature_period_defect=eps,period_peak=float(hs[np.argmax(ell)]),
             raw_log=float(np.max(abs(np.log(raw)))),normalized_log=float(np.max(abs(np.log(normalized)))),
             normalized_radii=rad.min(axis=0).tolist(),normalized_pair_macro=abs(mr[-1]-mr[0])/2,
             normalized_initial_diameter=float(ds[0]),normalized_final_diameter=float(ds[-1]))
    with open('physical-area-and-marked-periods-of-the-actual-five-world-step-torus.json','w') as fp:json.dump(out,fp)
    print('RESULT '+json.dumps({k:v for k,v in out.items() if k!='period_energy'},separators=(',',':')))
if __name__=='__main__':main()
