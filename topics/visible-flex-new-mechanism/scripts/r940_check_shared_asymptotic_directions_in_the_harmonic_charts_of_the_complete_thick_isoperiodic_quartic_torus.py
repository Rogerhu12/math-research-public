"""Price the joint density symbol on the actual fully corrected world shapes in corresponding harmonic material charts."""
from pathlib import Path
import itertools,json
import numpy as np
from affine_prior import D
from harmonic_world import grid,wrapcoef,pull
from normal_density import transform
from class_reserve import interp
from density_mob import Family
from true_density import hloads
import exact_periods as hp
import geometry as E


def surface(fam,t,pars,shape,z,href,area0):
    raw=grid(*shape).reshape(-1,2);base=fam.at(t);jets=E.Basis(raw,81,89,2).jets(base);T=jets[:,1:3]
    def periods(L):return hp.Periods((T@L.T).reshape(*shape,2,3))
    def jac(o,gens):
        rows=[]
        for f in hloads(o):
            f=f.reshape(-1,2,3);B=np.einsum('pki,pkj->ij',f,T)
            rows.append(np.einsum('ij,bij->b',B,gens))
        return np.array(rows)
    o=periods(np.eye(3))
    if href is None:href=o.H[0].copy()
    J=jac(o,D);generators=np.einsum('ka,kij->aij',J.T@np.linalg.inv(J@J.T),D)
    # These generators span the row space of the full derivative at zero correction.
    c=np.zeros(2)
    for _ in range(8):
        L=np.eye(3)+np.einsum('a,aij->ij',c,generators);o=periods(L);r=o.H[0]-href
        if abs(r).max()<2e-12:break
        c-=np.linalg.solve(jac(o,generators),r)
    if abs(r).max()>2e-10:raise ArithmeticError('marked period correction')
    b=pars[:3];X=jets[:,0]@L.T;D0=(1-2*(X@b)+(b@b)*(X*X).sum(1)).reshape(*shape)
    wa=np.mean(o.density/D0**2)
    if area0 is None:area0=wa
    scale=np.sqrt(area0/wa)
    chart=wrapcoef(o.U.reshape(-1,2)-raw,*shape)
    x,K=pull(chart,z+pars[3:]);Ki=np.linalg.inv(K)
    W=scale*transform(E.Basis(x,81,89,2).jets(base)@L.T,b)
    n=np.cross(W[:,1],W[:,2]);n/=np.linalg.norm(n,axis=-1)[:,None]
    E0=np.einsum('pi,pjki->pjk',n,W[:,[3,4,4,5]].reshape(-1,2,2,3))
    B=Ki.swapaxes(1,2)@E0@Ki
    Tz=Ki.swapaxes(1,2)@W[:,1:3];G=Tz@Tz.swapaxes(1,2)
    kval=np.linalg.det(B)/np.linalg.det(G)
    coeff=np.c_[B[:,0,0],B[:,0,1],B[:,1,1]]
    coeff/=np.maximum(np.sqrt(coeff[:,0]**2+2*coeff[:,1]**2+coeff[:,2]**2),1.e-16)[:,None]
    return coeff,kval,np.sqrt(np.linalg.det(G)),href,area0,float(np.abs(r).max())


def resultant(U,V):
    a,b,c=U.T;d,e,f=V.T
    return (c*d-a*f)**2-4*(b*f-c*e)*(a*e-b*d)


def prices(C,K,times,shape,all_shifts):
    C=np.array(C);K=np.array(K);n,m=shape;rows=[]
    for i,j in itertools.combinations(range(len(times)),2):
        r=resultant(C[i],C[j])
        lo=int(r.argmin());hi=int(r.argmax())
        rows.append([float(times[i]),float(times[j]),float(r[lo]),float(r[hi]),lo,hi,
            float(K[i,lo]),float(K[j,lo]),float(K[i,hi]),float(K[j,hi])])
    shifts=[]
    if all_shifts:
        v=C[-1].reshape(n,m,3)
        for a,b in itertools.product(range(n),range(m)):
            r=resultant(C[0],np.roll(v,(a,b),axis=(0,1)).reshape(-1,3))
            shifts.append([a,b,float(r.min()),float(r.max())])
    return np.array(rows),np.array(shifts)


def main():
    p=Path('previous');w=Path('world');w.mkdir(exist_ok=True);fam=Family(p)
    ct=np.load(p/'geometry-reserved-canonical-conformal-controls.npz')
    T=np.r_[0.,.125,.25,.375,.5,.625,.75,.875,1.];shape=(55,63);z=grid(*shape,.317).reshape(-1,2);out=[]
    for hr in [(65,73),(109,121)]:
        C=[];K=[];A=[];href=None;area=None;errors=[]
        for t in T:
            c,k,a,href,area,err=surface(fam,t,interp(t,ct['times'],ct['coeff']),hr,z,href,area)
            C.append(c);K.append(k);A.append(a);errors.append(err)
        rr,sh=prices(C,K,T,shape,True)
        k=int(sh[:,2].argmax());j=int(sh[:,3].argmin());nfail=int(sum((rr[:,2]<0)&(rr[:,3]>0)))
        summary=dict(harmonic_shape=hr,phase_pairs=len(rr),pairs_showing_both_signs=nfail,
            endpoint_zero_translation=rr[np.isclose(rr[:,0],0)&np.isclose(rr[:,1],1)].tolist(),
            endpoint_translation_count=len(sh),translations_showing_both_signs=int(sum((sh[:,2]<0)&(sh[:,3]>0))),
            largest_over_translations_of_spatial_min=sh[k].tolist(),smallest_over_translations_of_spatial_max=sh[j].tolist(),
            maximum_period_residual=float(max(errors)),minimum_curvature=float(np.min(K)),maximum_curvature=float(np.max(K)))
        print('full joint normal-density symbol actual quartic sample',summary,flush=True);out.append(summary)
        np.savez_compressed(w/f'actual-paired-density-characteristics-{hr[0]}.npz',material=z,times=T,
            coefficients=C,curvature=K,area_density=A,pairs=rr,translated_pairs=sh)
    (w/'physical-quartic-joint-characteristic-prices.json').write_text(json.dumps(out))
if __name__=='__main__':main()
