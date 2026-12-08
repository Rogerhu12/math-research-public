"""Move the complete physical family against a spatial common SPD tensor while retaining both actual endpoint motions."""
from pathlib import Path
from types import SimpleNamespace
import json
import numpy as np
from scipy.special import logsumexp,softmax
import normal_density as n
import full_gn as core
import free_harmonic_density as fd
import free_density_world as prior
from real_chart import RealWorldSamples
from tensor_load import shear,components_load
from tensor_jac import columns
from class_reserve import interp
from density_mob import Family
from harmonic_world import grid

DENSITY=fd.range_objective
BASE_NORMAL=core.normal_matrix


def full_objective(samples,beta=18.,gamma=11.,fourth=.13,loads=False):
    q,_,center=DENSITY(samples,beta,gamma,fourth,False)
    ell=np.array([s.ell for s in samples]);ab=np.array([shear(s) for s in samples])
    nt,nz=ell.shape
    dev=ab-ab.mean(axis=0)
    q['shape_squared']=float(np.mean((dev*dev).sum(-1)))
    q['shape_max_span']=float(np.max(np.ptp(ab,axis=0)))
    q['loss']+=q['shape_squared']
    grad=None
    if loads:
        p=softmax(beta*ell,axis=0);m=softmax(-beta*ell,axis=0)
        gap=(logsumexp(beta*ell,axis=0)+logsumexp(-beta*ell,axis=0)-2*np.log(nt))/beta
        dlog=(p-m)*softmax(gamma*gap)[None,:]+2*fourth*(ell-ell.mean(0))/(nt*nz)
        grad=[components_load(s,np.c_[v,2*dv/(nt*nz)]) for s,v,dv in zip(samples,dlog,dev)]
    return q,grad,center


def full_matrices(states,C,T,z):
    J=[];vals=[]
    for ph in states:
        v=prior.local(C,T,ph.t);s=RealWorldSamples(ph,v[:-2],ph.shift+v[-2:],z)
        J.append(columns(s));vals.append(np.c_[s.ell,shear(s)])
    return J,np.array(vals)


def full_normal(J,L,times,T):
    Q=BASE_NORMAL([q[:,0] for q in J],L[:,:,0],times,T)
    # The following are the Schur complements of the two eliminated site-dependent shear means.
    nt,nz=L.shape[:2]; nn=len(T)*core.DIM
    for k in (1,2):
        avg=np.zeros((nz,nn));v=np.zeros((nn,nn))
        for t,j in zip(times,J):
            a=j[:,k];h=a.T@a/(nt*nz)
            mix=prior.mix(T,t)
            for i,wi in mix:
                si=slice(i*core.DIM,(i+1)*core.DIM);avg[:,si]+=wi*a/nt
                for l,wl in mix:v[si,slice(l*core.DIM,(l+1)*core.DIM)]+=wi*wl*h
        Q+=2*(v-avg.T@avg/nz)
    return .5*(Q+Q.T)


def full_price(G,L,ab,H,ref_area):
    Q=np.linalg.cholesky(H/np.sqrt(np.linalg.det(H)));inv=np.linalg.inv(Q)
    a,b=np.mean(ab,axis=0).T;c=np.sqrt(1+a*a+b*b)
    form=np.empty((len(a),2,2));form[:,0,0]=c+a;form[:,0,1]=form[:,1,0]=b;form[:,1,1]=c-a
    scale=.5*(np.exp(L.min(0))+np.exp(L.max(0)))*ref_area
    common=(inv.T@form@inv)*scale[:,None,None]
    lo=np.linalg.inv(np.linalg.cholesky(common));ev=np.linalg.eigvalsh(lo[None]@G@lo.swapaxes(-1,-2)[None])
    ext=[float(ev.min()),float(ev.max())]
    return dict(complete_relative_extrema=ext,actual_relative_radius=max(1-ext[0],ext[1]-1),
        full_log_peak=float(np.abs(np.log(ev)).max()),shape_span=float(np.ptp(ab,axis=0).max()),
        density_range=float(np.ptp(L,axis=0).max())),common


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    z=grid(39,45,.347).reshape(-1,2);fam=Family(p)
    par=np.load(p/'geometry-reserved-canonical-conformal-controls.npz')
    ct,cc,cap=par['times'],par['coeff'],float(par['diameter_cap'])
    f=np.load(p/'whole-free-initial-density-and-physical-coefficients.npz');T,C=f['times'],f['coefficients']
    tab=np.load(p/'actual-complete-time-canonical-density-fields-and-common-center.npz')
    tt,geo=tab['times'],tab['geometry'];chosen=[]
    for i in np.argsort(-geo[:,:2].max(1)):
        if geo[i,:2].max()<.9989:break
        if min([abs(tt[i]-a) for a in chosen]+[2])>.02:chosen.append(tt[i])
        if len(chosen)==5:break
    clock=np.unique(np.r_[T,(T[1:]+T[:-1])/2,chosen])
    ref=None;checks=[];rng=np.random.default_rng(481010)
    for t in (0.,.5,1.):
        ph,ref=n.inputs(fam,interp(t,ct,cc),t,(57,65),(41,47),z,cap,ref);v=prior.local(C,T,t)
        sample=RealWorldSamples(ph,v[:-2],ph.shift+v[-2:],z);J=columns(sample,6)
        d=rng.normal(size=len(v));d/=np.linalg.norm(d)
        w=rng.normal(size=(len(z),3));w/=np.linalg.norm(w)
        pred=J@d;tr=abs(np.sum(pred*w)-components_load(sample,w)@d);err=[]
        for eps in (1.5e-5,4e-6):
            vals=[]
            for sign in (-1.,1.):
                test=v+sign*eps*d
                ss=RealWorldSamples(ph,test[:-2],ph.shift+test[-2:],z);vals.append(np.c_[ss.ell,shear(ss)])
            err.append(np.max(abs(pred-(vals[1]-vals[0])/(2*eps)),axis=0).tolist())
        checks.append([t,float(tr),err]);print('complete shape-area tensor gradient check',checks[-1],flush=True)
        if tr>4e-7 or np.min(err,axis=0).max()>1.e-4:raise ArithmeticError('actual complete-tensor derivative')
    fd.HarmonicSamples=RealWorldSamples;fd.range_objective=full_objective
    st=prior.timeold.states(fam,ct,cc,cap,clock,(57,65),(133,143),z)
    lam=1.;trust=.0028;old=C.copy();events=[];initial=core.dynamic(st,C,T,z,lam)
    print('whole true Gram field initial',len(T),len(st),initial,flush=True)
    for step in range(7):
        cur,g,c,A=core.dynamic(st,C,T,z,lam,True);repair=cur['excess']>2.e-8
        if repair:
            Q=np.eye(len(g))
        else:
            J,L=full_matrices(st,C,T,z)
            Q=np.zeros((len(g),len(g)));Q[:-1,:-1]=full_normal(J,L,clock,T);Q[-1,-1]=.2
            del J
        if repair:
            # Phase I changes the geometry first. Every accepted trial must reduce the measured largest violation.
            direction_gradient=np.zeros_like(g);Quse=.025*Q
        else:
            direction_gradient=g;Quse=Q
        qp=core.solve_qp(Quse,direction_gradient,c,A,trust,cur['excess'])
        if qp.x is None or qp.info.status_val not in (1,2,7):
            trust*=.5;continue
        dc=qp.x[:-2].reshape(C.shape);dl=qp.x[-2];moved=False
        for alpha in (1.,.5,.25,.125,.0625):
            try:trial=core.dynamic(st,C+alpha*dc,T,z,lam+alpha*dl)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
            if repair:
                acceptable=trial['excess']<max(2e-8,cur['excess']-max(1e-8,1e-4*cur['excess']))
            else:
                acceptable=trial['excess']<=2e-8 and trial['loss']<cur['loss']-1e-7
            if acceptable and min(trial['macro'])>.30:
                C+=alpha*dc;lam+=alpha*dl;events.append([step,alpha,trial,qp.info.status]);moved=True
                print('accepted physical full-tensor direction',events[-1],flush=True);break
        trust=min(.0035,trust*1.13) if moved else trust*.5
        np.savez_compressed(out/'all-three-physical-gram-gauss-newton-controls.npz',times=T,coefficients=C,
                            diameter_scale=lam,reference_cap=cap)
    del st
    ht=np.unique(np.r_[tt,chosen,np.arange(61)/60,T]);z=grid(65,71,.297).reshape(-1,2);ref=None
    G=[[],[]];L=[[],[]];AB=[[],[]];times_geo=[];ends=[];di=[]
    for t in ht:
        ph,ref=n.inputs(fam,interp(t,ct,cc),t,(89,99),(153,167),z,cap,ref);ph.r=cap*lam/10
        for j,co in enumerate([C,old]):
            v=prior.local(co,T,t);ss=RealWorldSamples(ph,v[:-2],ph.shift+v[-2:],z)
            G[j].append(ss.worldG);L[j].append(ss.ell);AB[j].append(shear(ss))
            if j==0:
                g,_=ph.state(v[:-2],ph.shift+v[-2:],False)
                times_geo.append([g['focal'],g['ball'],g['Hres'],g['chartdet']])
                if t in (0,1):ends.append(ss);di.append(prior.diameter(ph,v[:-2],ss,False))
    result,common=full_price(np.array(G[0]),np.array(L[0]),np.array(AB[0]),ref.H,ref.A)
    before,_=full_price(np.array(G[1]),np.array(L[1]),np.array(AB[1]),ref.H,ref.A)
    a=np.array(times_geo);motion=fd.two_motions(*ends,cap,False)[0]/lam
    report=dict(updated=result,original=before,directions=len(events),unknowns=C.size+1,held=len(ht),
        focal=float(a[:,0].max()),ball=float(a[:,1].max()),period=float(a[:,2].max()),min_chart=float(a[:,3].min()),
        initial_and_terminal_chords=di,diameter_scale=float(lam),signed=motion.tolist(),jacobian=checks)
    print('all registered world Grams after joint normal and diameter steps',report,flush=True)
    np.savez_compressed(out/'held-whole-three-gram-and-one-common-metric.npz',times=ht,z=z,common=common,
        all_G=np.array(G[0]),ell=L[0],geometry=times_geo)
    (out/'real-three-gram-joint-direction-and-independent-checks.json').write_text(json.dumps([report,events,initial],default=lambda v:v.item()))
if __name__=='__main__':main()
