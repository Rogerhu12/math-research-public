"""Correct only the time intervals containing newly measured physical violations. Leave both endpoint worlds and charts unchanged."""
import json
from pathlib import Path
import numpy as np
import osqp
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack,eye,diags
from signed_repair import normal,Family,interp,coeff,grid,RealWorldSamples
from registered_contacts import contacts,PhysicalState
from actual_contacts import contact_rows
from mode_quotient import physical_moments


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    prior=np.load(p/'hazard-localized-period-preserving-world-controls.npz')
    T,C=prior['times'],prior['coefficients'];lam=float(prior['diameter_scale']);cap=float(prior['reference_cap'])
    good=np.load(p/'signed-measure-curvature-restored-physical-controls.npz')
    Gt,Gc=good['times'],good['coefficients']
    saved=np.load(p/'held-hazard-localized-physical-world-and-harmonic-table.npz')
    ht=saved['times'];risk=saved['geometry'][:,:2].max(1);sites=saved['site'];H=saved['common']
    Q=np.linalg.inv(np.linalg.cholesky(H))
    old=json.loads((p/'localized-period-area-and-two-signed-motions-tube-restoration.json').read_text())
    shaped=np.load(p/'geometry-reserved-canonical-conformal-controls.npz');fam=Family(p);reference=None
    def phase(t,points=sites,full=False):
        nonlocal reference
        ph,reference=normal.inputs(fam,interp(t,shaped['times'],shaped['coeff']),t,(95,107),
                                   (151,163) if full else (9,11),points,cap,reference)
        ph.r=lam*cap/10
        return ph
    phase(0.,sites[:1])
    if max(risk[0],risk[-1])>=1:
        raise ArithmeticError('preserving both endpoint worlds cannot correct the archived endpoint geometry')
    ctr=[]
    for i in np.argsort(-risk):
        if risk[i]<.99950:break
        t=float(ht[i])
        if t==0 or t==1:continue
        if all(abs(t-c)>.006 for c in ctr):ctr.append(t)
    ctr=np.sort(ctr)
    if not len(ctr):raise ArithmeticError('no measured high-risk interior station')
    width=np.minimum(.017,np.minimum(.85*ctr,.85*(1-ctr)))
    def weights(t):
        B=np.maximum(0.,1-((t-ctr)/width)**2)**3
        return B/max(1.,B.sum())
    if np.max(weights(0.))!=0 or np.max(weights(1.))!=0:raise ArithmeticError('support meets a signed witness endpoint')
    n=C.shape[1]-2;params=np.zeros((len(ctr),n+1))
    def controls(t,A):
        x=coeff(T,C,t).copy();w=weights(t);delta=coeff(Gt,Gc,t)[:-2]-x[:-2]
        x[:-2]+=w@A[:,:-1]+(w@A[:,-1])*delta
        return x,delta
    def model_row(J,t):
        v,delta=controls(t,params);d=np.c_[J,J@delta]
        return csr_matrix((weights(t)[None,:,None]*d[:,None,:]).reshape(len(d),-1))
    def save(roundno):
        np.savez_compressed(out/'compact-window-physical-curvature-correction.npz',centers=ctr,width=width,
                coefficients=params,parent_times=T,parent=C,reference_times=Gt,reference=Gc,lam=lam,cap=cap,round=roundno)
    cache={};bank={};small=sites[::max(1,len(sites)//281)];qsmall=Q[::max(1,len(sites)//281)]
    def get(t):
        t=float(t)
        if t not in cache:cache[t]=phase(t,small)
        return cache[t]
    def find(t,shape):
        ph=get(t);v,_=controls(t,params);s=PhysicalState.make(ph,v[:-2],ph.r)
        d=contacts(s,shape)
        return {k:d[k] for k in ('focal_sites','ball_pairs','diameter_pairs')},float(max(d['focal'].max(),d['ball'].max()))
    def add_times(ts,shape):
        for t in np.unique(ts):
            if weights(t).sum()==0:continue
            d,_=find(t,shape);t=float(t)
            if t in bank:d={k:np.unique(np.vstack([d[k],bank[t][k]]),axis=0) for k in d}
            bank[t]=d
    def values(A,der=False):
        vals=[];rows=[]
        for t,d in bank.items():
            v,_=controls(t,A);out=contact_rows(get(t),v[:-2],d,der)
            if der:
                x,J=out;rows.append(model_row(J[:,:-2],t))
            else:x=out
            vals.extend(x-.9988)
        return np.asarray(vals),vstack(rows,format='csr') if der else None
    def small_metric(A):
        worst=0.
        for t in ctr:
            ph=get(t);v,_=controls(t,A);s=RealWorldSamples(ph,v[:-2],ph.shift+v[-2:],small)
            e=np.linalg.eigvalsh(qsmall@s.worldG@qsmall.swapaxes(1,2))
            worst=max(worst,1-e.min(),e.max()-1)
        return worst
    raw=np.unique(np.r_[ht[risk>=.99985],ctr,np.concatenate([ctr+a*width for a in (-.58,.58)])])
    add_times(raw,(147,159));metric0=small_metric(params);history=[]
    print('actual compact supports and former violation',ctr,width,np.sum(risk>=1),metric0,len(bank),flush=True)
    for it in range(6):
        if it in (2,4):
            probes=np.unique(np.r_[np.concatenate([ctr+a*width for a in (-.79,-.37,0.,.37,.79)]),
                                  ht[(risk>.9982)&(np.array([weights(t).sum() for t in ht])>0)]])
            add_times(probes,(155,167))
        excess,A=values(params,True);worst=float(excess.max())
        if worst<2e-7 and it>=2:break
        trust=np.tile(np.r_[np.full(n,.0014),.6],len(ctr));lower=-trust;upper=trust.copy()
        lower[n::n+1]=np.maximum(lower[n::n+1],-params[:,-1])
        upper[n::n+1]=np.minimum(upper[n::n+1],1-params[:,-1])
        lp=linprog(np.r_[np.zeros(params.size),1.],A_ub=hstack([A,-np.ones((len(excess),1))]),
                   b_ub=-excess,bounds=list(zip(lower,upper))+[(0.,.05)],method='highs')
        if not lp.success:history.append(dict(iteration=it,failure=lp.message));break
        lim=-excess+lp.x[-1]+2e-7;I=eye(params.size,format='csc')
        qp=osqp.OSQP();scale=np.tile(np.r_[np.full(n,1.),.003],len(ctr))
        qp.setup(P=diags(scale**2,format='csc'),q=np.zeros(params.size),A=vstack([A,I],format='csc'),
                 l=np.r_[np.full(len(lim),-np.inf),lower],u=np.r_[lim,upper],eps_abs=2e-8,eps_rel=2e-8,
                 max_iter=16000,verbose=False,polishing=True)
        qp.warm_start(x=lp.x[:-1]);sol=qp.solve()
        direction=(sol.x if sol.x is not None and sol.info.status_val in (1,2) else lp.x[:-1]).reshape(params.shape)
        trials=[];accepted=False
        for h in (1.,.5,.25,.125,.0625):
            nextA=params+h*direction;v,_=values(nextA);e=small_metric(nextA)
            trials.append([h,float(v.max()),e])
            if v.max()<worst-1e-8 and e<=max(metric0+.0008,.4104):
                params=nextA;accepted=True;break
        history.append(dict(i=it,before=worst,predicted=lp.x[-1],accepted=accepted,trials=trials))
        save(it)
        print('actual compact physical update',history[-1],flush=True)
        if not accepted:break
    save(len(history))
    active=np.asarray([weights(t).sum()>0 for t in ht])
    xx=np.unique(np.r_[ht[active],np.concatenate([c+w*np.cos(np.pi*(np.arange(19)+.37)/19) for c,w in zip(ctr,width)]),
                       [t for t in T if weights(t).sum()>0]])
    # Outside the union the deformation, phase translation, and the inverse harmonic chart are literally identical.
    oldbound=float(old['common']['actual_relative_radius'])
    gram_bound=oldbound;gg=[];mom=[];bytime=[]
    for i,t in enumerate(xx):
        ph=phase(t,sites,True);v,_=controls(t,params);s=RealWorldSamples(ph,v[:-2],ph.shift+v[-2:],sites)
        e=np.linalg.eigvalsh(Q@s.worldG@Q.swapaxes(1,2));er=float(max(1-e.min(),e.max()-1))
        gram_bound=max(gram_bound,er);bytime.append(er)
        phys=PhysicalState.make(ph,v[:-2],ph.r);d=contacts(phys,(161,173))
        stata,_=ph.state(v[:-2],ph.shift+v[-2:],False)
        gg.append([max(stata['focal'],d['focal'].max()),max(stata['ball'],d['ball'].max()),stata['chartdet'],stata['Hres']])
        mom.append(physical_moments(s.o))
        if i%17==0 or i+1==len(xx):
            np.savez_compressed(out/'new-compact-support-physical-audit.npz',time=xx[:i+1],geometry=gg,moments=mom,metric=bytime)
    gg=np.asarray(gg);all_geo=np.vstack([saved['geometry'][~active],gg]);tt=np.r_[ht[~active],xx]
    outcome=dict(old=len(ht),unchanged=int((~active).sum()),changed_and_new=len(xx),controls=len(ctr),
        curvature=float(all_geo[:,0].max()),curvature_time=float(tt[np.argmax(all_geo[:,0])]),
        ball=float(all_geo[:,1].max()),ball_time=float(tt[np.argmax(all_geo[:,1])]),chart=float(all_geo[:,2].min()),
        period=float(all_geo[:,3].max()),old_global_metric_upper=oldbound,changed_metric_max=float(max(bytime)),
        combined_metric_upper=gram_bound,unchanged_signed=old['motion'],unchanged_endpoint=old['endpoint'],
        unchanged_complex_endpoint=old['complex_endpoint'],unchanged_diameters=old['initial_terminal_diameter'],history=history)
    (out/'compact-physical-late-time-correction-and-all-unchanged-stations.json').write_text(json.dumps(outcome,default=lambda x:x.item()))
    print('true late-time repair, original exterior and unchanged endpoints', {k:v for k,v in outcome.items() if k!='history'},flush=True)


if __name__=='__main__':
    main()
