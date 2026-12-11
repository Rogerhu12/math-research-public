"""Apply compact physical Hessian corrections at the measured smooth focal peaks."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r940_recover_dense_actual_smooth_normal_and_radial_jets_on_the_spectrally_corrected_nonconvex_rolling_sphere import use
from r940_put_one_finite_common_negative_curvature_site_and_genuine_radial_physical_steps_in_the_opened_sphere import quadratic,taper,tensors,tangent
from r940_adjust_an_entire_nonconvex_rolling_sphere_using_six_spectral_rows_two_moments_and_a_protected_axial_width import applied,local_prices


def additions(p,E,centers,radii,A,const):
    bank=[]
    for v,d,M,h in zip(centers,radii,A,const):
        a=quadratic(p,E,v,d,M)
        if h!=0:a=tuple(i+h*j for i,j in zip(a,taper(p,E,v,d)))
        bank.append(a)
    return tuple(np.stack(z,axis=1) for z in zip(*bank))


def run(q,raw,original,smaller,larger,extra,out,phase,parent=None):
    p=np.vstack((raw['p'],raw['guard_p'],extra['p']))
    E=np.stack([tangent(v) for v in p])
    base=tuple(np.concatenate((raw[i],raw[j],extra[k])) for i,j,k in
               [('rho','guard_rho','r'),('spherical_gradient','guard_g','g'),('spherical_hessian','guard_H','H')])
    z=use(base,p,E,original,smaller,larger)
    radius=q['tube'];center=original['center'];width=larger['width_dirs'] if larger is not None else np.empty((0,3))
    protected=np.vstack((raw['p'][-10:],center,width))
    peak=lambda z: np.max(np.abs(tensors(*z)[2]),axis=1)*radius
    if parent is None:
        prev=np.zeros(0);Zp=z;prior=[[] for _ in range(4)]
    else:
        prev=parent['coeff'];prior=[list(parent[k]) for k in ('centers','radii','quadratic','constant')]
        Zp=applied(z,additions(p,E,*[parent[k] for k in ('centers','radii','quadratic','constant')]),prev)
    f0=peak(Zp);initial=float(f0.max());selected=[]
    for i in np.argsort(f0)[::-1]:
        if f0[i]<q['seed_threshold']:break
        if not selected or max(p[selected]@p[i])<np.cos(q['separation']):selected.append(i)
        if len(selected)>=q['limit']:break
    C,R,AA,cc=prior
    for i in selected:
        v=p[i];dist=np.min(np.arccos(np.clip(protected@v,-1,1)))
        t0,t1=E[i].T
        Ms=[np.outer(t0,t0),np.outer(t1,t1),np.outer(t0,t1)+np.outer(t1,t0),np.zeros((3,3))]
        for r in np.unique(np.minimum(q['patch_radii'],.87*dist)):
            if r<.012:continue
            for k,M in enumerate(Ms):
                C.append(v);R.append(r);AA.append(M);h=r*r/5 if k==3 else 0.;cc.append(h)

    C,R,AA,cc=map(np.asarray,(C,R,AA,cc))
    # Each quadratic is tangent at the cap center. Writing t for its taper
    # coordinate bounds t^4(1−t) by 256/3125. Pay the literal tangency defect.
    un=C/np.linalg.norm(C,axis=1)[:,None];normal_part=np.linalg.norm(np.einsum('nij,nj->ni',AA,un),axis=1)
    bounds=abs(cc)+np.linalg.norm(AA,ord=2,axis=(1,2))*(1-np.cos(R))*256/3125+2*normal_part+2e-11
    if not len(C):raise ValueError('no nonprotected new true focal directions')
    bank=additions(p,E,C,R,AA,cc)
    coef=np.r_[prev,np.zeros(len(C)-len(prev))];history=[]
    n=len(C);train=(np.arange(len(p))%5!=3)|(f0>=.995)
    for it in range(q['iterations']):
        now=applied(z,bank,coef);cost=peak(now);imax=int(np.argmax(cost))
        if cost[imax]<q['accept']:break
        active=train.copy();active[imax]=True
        cg,mg,_,_=local_prices(tuple(v[active] for v in now),tuple(v[active] for v in bank),radius)
        # Margins for all signed normal curvatures; epigraph permits partial repair.
        # The global sum of absolute maximum scalar displacements is bounded for the accumulated field.
        from scipy.sparse import csr_matrix,hstack,vstack,eye
        Z=csr_matrix((len(cg),n));Id=eye(n,format='csr');O=csr_matrix((n,1));D=csr_matrix(cg)
        A=vstack([hstack([D,-D,Z,-np.ones((len(cg),1))]),
                  hstack([Id,-Id,-Id,O]),hstack([-Id,Id,-Id,O]),
                  csr_matrix(np.r_[np.zeros(2*n),bounds,0.][None,:]),
                  csr_matrix(np.r_[np.ones(2*n),np.zeros(n+1)][None,:])],format='csr')
        rhs=np.r_[mg,-coef,coef,q['amplitude_bound'][phase],q['coefficient_trust']]
        sol=linprog(np.r_[np.full(2*n,q['l1_penalty']),np.full(n,1e-8),1.],A_ub=A,b_ub=rhs,
                    bounds=[(0,q['component_trust'])]*(2*n)+[(0,None)]*(n+1),method='highs')
        if not sol.success:break
        step=sol.x[:n]-sol.x[n:2*n]
        for tau in (1.,.5,.25,.125,.0625,.03125):
            trial=coef+tau*step;st=applied(z,bank,trial);pk=peak(st);sup=tensors(*st)[3]
            if pk.max()<cost[imax]-1e-8 and sup.min()>.975:
                coef=trial;history.append([it,tau,float(pk.max()),int((pk>1).sum()),float(abs(coef)@bounds)])
                break
        else:
            missing=np.flatnonzero(~train)
            if len(missing):
                train[missing]=True;continue
            break
        train[np.argsort(pk)[-q['exchange']:]]=True
    now=applied(z,bank,coef);_,_,ks,sup=tensors(*now);val=peak(now);ip=int(np.argmax(val))
    eta=float(abs(coef)@bounds)
    gap=np.cos(R)[None,:]-protected@C.T
    good=abs(coef)>0
    clearance=float(gap[:,good].min()) if np.any(good) else float(gap.min())
    assert clearance>0
    norm=np.linalg.norm(z[1]-now[1],axis=1)
    report=dict(phase=phase,sites=len(p),directions=n,initial=initial,terminal=float(val.max()),initial_bad=int(np.sum(f0>=1)),
                final_bad=int(np.sum(val>=1)),address=p[ip].tolist(),support=float(sup.min()),minK=float(np.min(ks.prod(axis=1))),
                change_bound=eta,min_clearance=clearance,gradient_change=float(norm.max()),history=history)
    print('CORRECTION ON GENUINE SMOOTH WORLDS',json.dumps(report),flush=True)
    np.savez_compressed(out/f'repaired-smooth-rolling-section-{phase}.npz',
                        centers=C[good],radii=R[good],quadratic=AA[good],constant=cc[good],coeff=coef[good],
                        protected=protected,addresses=p,focal=val,initial_focal=f0,worst=p[ip],displacement_bounds=bounds[good])
    return report


def main():
    q=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    raw,sp,prev,extra=map(Path,sys.argv[3:7]);rr=sorted(raw.rglob('phase-*-complete-material-rays.npz'));pa=sorted(raw.rglob('physical-nonconvex-*.npz'))
    sc=sorted(sp.rglob('physical-spectral-step-*.npz'));st=sorted(prev.rglob('new-spatial-spectrum-and-curvature-phase-*.npz'));dd=sorted(extra.rglob('additional-true-shell-jets-*.npz'))
    pr=sorted(Path(sys.argv[7]).rglob('repaired-smooth-rolling-section-*.npz')) if len(sys.argv)>7 else []
    assert len(rr)==len(pa)==len(dd)==3 and len(sc)==len(st)==2
    reports=[]
    for j in range(3):
        reports.append(run(q,np.load(rr[j]),np.load(pa[j]),np.load(sc[j-1]) if j else None,np.load(st[j-1]) if j else None,np.load(dd[j]),out,j,np.load(pr[j]) if pr else None))
        (out/'physical-curvature-and-budget.json').write_text(json.dumps(reports,indent=2))


if __name__=='__main__':main()
