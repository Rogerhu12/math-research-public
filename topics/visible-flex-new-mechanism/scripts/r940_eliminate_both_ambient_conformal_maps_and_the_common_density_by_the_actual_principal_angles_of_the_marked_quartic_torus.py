"""Test all ambient conformal denominators on both actual isoperiodic endpoint shapes, with a free common density."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize
from affine_prior import D
from harmonic_world import grid,wrapcoef,pull
from normal_density import transform
from density_mob import Family
from true_density import hloads
import exact_periods as hp
import geometry as E

def stored_entire_shape(fam,t,pars,hshape,sh,H,area):
    w=fam.at(t);r=grid(*hshape).reshape(-1,2);z=grid(*sh,.431).reshape(-1,2)
    T=E.Basis(r,81,89,1).jets(w)[:,1:3]
    def periods(L):return hp.Periods((T@L.T).reshape(*hshape,2,3))
    def derivative(o,ds):
        return np.array([np.einsum('ij,hij->h',np.einsum('pki,pkj->ij',f.reshape(-1,2,3),T),ds) for f in hloads(o)])
    o=periods(np.eye(3));J=derivative(o,D);ds=np.einsum('ka,kij->aij',J.T@np.linalg.inv(J@J.T),D)
    if H is None:H=o.H[0].copy()
    a=np.zeros(2)
    for _ in range(8):
        L=np.eye(3)+np.einsum('a,aij->ij',a,ds);o=periods(L);e=o.H[0]-H
        if max(abs(e))<3e-12:break
        a-=np.linalg.solve(derivative(o,ds),e)
    assert max(abs(e))<5e-11
    b=pars[:3];x=E.Basis(r,81,89,0).jets(w)[:,0]@L.T;den=1-2*x@b+np.dot(b,b)*np.sum(x*x,axis=1)
    A=(o.density.ravel()/den**2).mean()
    if area is None:area=A
    U=wrapcoef(o.U.reshape(-1,2)-r,*hshape);v,K=pull(U,z+pars[3:])
    Y=np.sqrt(area/A)*transform(E.Basis(v,81,89,2).jets(w)@L.T,b)
    F=Y[:,0];T=np.linalg.inv(K).swapaxes(1,2)@Y[:,1:3]
    rho=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
    assert rho.min()>0
    V=np.c_[np.ones(len(F)),F,(F*F).sum(1)]/np.sqrt(rho)[:,None]
    Q,rv=np.linalg.qr(V,mode='reduced')
    return Q.reshape(*sh,5),np.linalg.cond(rv),H,area

def compare(Q,P):
    n,m=Q.shape[:2];u=np.fft.fft2(Q,axes=(0,1));v=np.fft.fft2(P,axes=(0,1))
    products=np.conj(u[:,:,:,None])*v[:,:,None,:]
    cc=np.fft.ifft2(products,axes=(0,1)).real
    sv=np.linalg.svd(cc,compute_uv=False)[...,0];ii=np.unravel_index(np.argmax(sv),sv.shape)
    f=np.fft.fftfreq(n)*n;g=np.fft.fftfreq(m)*m
    def cosine(x):
        phase=np.exp(2j*np.pi*(f[:,None]*x[0]+g[None,:]*x[1]))
        C=np.einsum('ij,ijkl->kl',phase,products).real/(n*m)
        return float(np.linalg.svd(C,compute_uv=False)[0])
    seeds=[np.array(ii)/[n,m]]
    for i in np.argsort(-sv.ravel()):
        z=np.array(np.unravel_index(i,sv.shape))/[n,m]
        if all(np.linalg.norm((x-z+.5)%1-.5)>.07 for x in seeds):seeds.append(z)
        if len(seeds)>=8:break
    cand=[]
    for st in seeds:
        ans=minimize(lambda x:-cosine(x),st,method='Nelder-Mead',options={'xatol':1.e-7,'fatol':1.e-12,'maxiter':90})
        cand.append([float(-ans.fun),*list(ans.x%1)])
    high,px,py=max(cand)
    rad=lambda x:float(np.sqrt(max(0.,1-x*x)))
    return dict(stations=n*m,zero_translation_lower=rad(sv[0,0]),grid_translation_lower=rad(sv[ii]),
            interpolated_optimized_translation_lower=rad(high),optimized_translation=[px,py],
            qr_mismatch_at_zero=abs(cosine([0,0])-sv[0,0])),sv

def main():
    out=Path('world');out.mkdir(exist_ok=True);prev=Path('previous')
    fam=Family(prev);pars=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz')['coeff'];reports=[]
    for hshape,sh in [((81,91),(61,67)),((113,123),(89,97))]:
        Q,ca,H,A=stored_entire_shape(fam,0,pars[0],hshape,sh,None,None);P,cb,_,_=stored_entire_shape(fam,1,pars[-1],hshape,sh,H,A)
        r,sv=compare(Q,P);r.update(harmonic=hshape,material=sh,conditioning=[ca,cb]);reports.append(r)
        np.savez_compressed(out/f'ambient-endpoint-rigidity-for-all-denominators-{sh[0]}.npz',endpoint0=Q,endpoint1=P,principal_cosines=sv)
        print('physical ambient conformal freedom at both marked torus endpoints',r,flush=True)
    (out/'all-ambient-mobius-relative-density-principal-angles.json').write_text(json.dumps(reports))
if __name__=='__main__':main()
