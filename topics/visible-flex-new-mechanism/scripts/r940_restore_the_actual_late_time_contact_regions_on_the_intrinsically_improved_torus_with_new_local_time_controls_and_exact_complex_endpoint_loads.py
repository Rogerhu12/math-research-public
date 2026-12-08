"""Use freshly localized foot pairs and new time knots on the returned four-step physical family."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack,eye,diags,kron
import osqp
from signed_repair import normal,Family,interp,coeff,grid,RealWorldSamples,embed,wt,shear,pair_peaks
from spectral_exchange import unpack,PhysicalState,contacts,spectral_rows,metrics
from physical_modes import physical_geometry,frozen_motion,sample
from mode_quotient import physical_moments,physical_load,quotient,FREQUENCIES

SCALES=np.linalg.norm(FREQUENCIES,axis=1)


def mode_data(s,derivative):
    m=physical_moments(s.o)
    if not derivative:return m
    rows=[]
    for j in range(3):
        e=np.eye(3,dtype=complex)[j]
        def row(c):
            S=physical_load(s.o,c)
            return s.phase.deriv(2*S@s.o.T,s.L,s.dL,s.T)
        rows.append(row(e)+1j*row(1j*e))
    return m,np.c_[rows,np.zeros((3,2))]


def accepted_direction(geom,ex,guard,ub,T,k):
    n=len(T)*k
    A=vstack([geom,guard],format='csc')
    rhs=np.r_[-ex,ub]
    slack=np.r_[np.full(len(ex),-1.),np.zeros(len(ub))]
    trust=.0023
    lp=linprog(np.r_[np.zeros(n),1.],A_ub=hstack([A,csr_matrix(slack[:,None])]),b_ub=rhs,
        bounds=[(-trust,trust)]*n+[(0.,.08)],method='highs')
    if not lp.success:return None,None
    hi=rhs-slack*(lp.x[-1]+3e-7)
    dt=np.diff(T);D=diags([-1/np.sqrt(dt),1/np.sqrt(dt)],[0,1],shape=(len(dt),len(T)))
    B=kron(D,eye(k),format='csr');I=eye(n,format='csc')
    qp=osqp.OSQP();qp.setup(P=(I+.012*B.T@B).tocsc(),q=np.zeros(n),
        A=vstack([A,I],format='csc'),l=np.r_[np.full(len(hi),-np.inf),np.full(n,-trust)],
        u=np.r_[hi,np.full(n,trust)],eps_abs=3e-7,eps_rel=3e-7,max_iter=15000,verbose=False,polishing=True)
    qp.warm_start(x=lp.x[:n]);v=qp.solve()
    raw=v.x if v.x is not None and v.info.status_val in (1,2) else lp.x[:n]
    return raw.reshape(len(T),k),float(lp.x[-1])


def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    f=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');fam=Family(prev)
    cd=np.load(prev/'joint-intrinsic-mode-and-tensor-physical-controls.npz')
    T0,parent=cd['times'],cd['coefficients'];lam,cap=float(cd['diameter_scale']),float(cd['reference_cap'])
    he=np.load(prev/'independent-physical-modes-metric-and-tube.npz')
    hz=he['times'];risk=he['geometry'][:,:2].max(1)
    worst=[]
    for i in np.argsort(-risk):
        if risk[i]<.994:break
        if all(abs(hz[i]-x)>.0055 for x in worst):worst.append(float(hz[i]))
        if len(worst)>=24:break
    T=np.unique(np.r_[T0,worst,0.,1.]);C=np.array([coeff(T0,parent,t) for t in T]);ref=None
    labels=np.load(prev/'actual-endpoint-labels-for-the-two-rotation-components.npz')['canonical']
    rec=json.loads((prev/'frozen-two-signed-dense-endpoint-measures.json').read_text())
    def phase(t,sh,z,geo=(9,11)):
        nonlocal ref
        p,ref=normal.inputs(fam,interp(t,f['times'],f['coeff']),t,sh,geo,z,cap,ref);p.r=lam*cap/10
        return p
    z=grid(35,41,.477).reshape(-1,2);st=[phase(t,(71,79),z) for t in T]
    ep=[phase(t,(95,107),labels) for t in (0.,1.)]
    old=np.load(prev/'actual-physical-contact-bank-3.npz');bank={};model={}
    def store_bank(t,d):
        t=float(t);keys=['focal_sites','ball_pairs','diameter_pairs']
        bank[t]={k:(d[k] if t not in bank else np.unique(np.vstack([bank[t][k],d[k]]),axis=0)) for k in keys}
        if t not in model:model[t]=phase(t,(89,101),labels)
    for j,t in enumerate(old['times']):store_bank(t,unpack(old,j))
    def exchange(times,shape):
        for t in times:
            p=model.get(float(t))
            if p is None:p=phase(t,(89,101),labels);model[float(t)]=p
            v=coeff(T,C,t);s=PhysicalState.make(p,v[:-2],p.r)
            store_bank(t,contacts(s,shape,t in (0.,1.)))
    exchange(np.unique(np.r_[worst,0.,1.]),(153,165))
    def ge(c,der):return physical_geometry([(model[t],d) for t,d in bank.items()],T,c,lam,der)
    def ends(c,der):
        mm=[];jac=[]
        for e in ep:
            v=coeff(T,c,e.t);s=RealWorldSamples(e,v[:-2],e.shift+v[-2:],labels)
            if der:
                m,J=mode_data(s,True);jac.append(J)
            else:m=mode_data(s,False)
            mm.append(m)
        ab=abs(abs(mm[1])-abs(mm[0]));q,a,b,info=quotient(mm[0],mm[1],SCALES)
        if not der:return ab,q
        sm=np.sign(abs(mm[1])-abs(mm[0]))
        j0=-sm[:,None]*(np.conj(mm[0])/abs(mm[0]))[:,None]*jac[0]
        j1=sm[:,None]*(np.conj(mm[1])/abs(mm[1]))[:,None]*jac[1]
        Z=embed(j0.real,0.,T)+embed(j1.real,1.,T)
        Q=embed((a.conj()@jac[0]).real[None],0.,T)+embed((b.conj()@jac[1]).real[None],1.,T)
        return np.r_[ab,q],vstack([Z,Q])
    def ppeak(c,der):
        ss,e,b,d,hi,lo=sample(st,c,T,z)
        if not der:return float(d.max())
        metrics.saved=e,b,d,hi,lo
        return spectral_rows(st,c,T,z)
    w0,q0=ends(C,False);limits=np.r_[w0,q0]+np.array([.00030,.00017,.00027,.00020])
    p0=ppeak(C,False);pmax=p0+.0015
    hist=[]
    print('new held high-risk times, actual endpoints, complex physical limits',len(T),worst,limits,p0,flush=True)
    for it in range(6):
        if it in (2,4):
            mids=(T[:-1]+T[1:])/2
            riskm=np.interp(mids,hz,risk);more=mids[np.argsort(-riskm)[:12]]
            exchange(np.unique(np.r_[worst[:12],more]),(149,161))
        ex,blocks=ge(C,True);g=vstack(blocks,format='csr')
        if len(ex)!=g.shape[0]:raise ArithmeticError('incomplete actual geometry rows')
        m,j=frozen_motion(ep,labels,rec,C,T,lam*cap,True)
        v,mode=ends(C,True);sp,d=ppeak(C,True)
        guard=vstack([-vstack(j),mode,sp],format='csr')
        ub=np.r_[m-.3013,limits-v,pmax-d]
        if ex.max()<1e-6 and it>=2:break
        dx,sl=accepted_direction(g,ex,guard,ub,T,C.shape[1])
        if dx is None:hist.append(dict(iteration=it,feasible=False));break
        trials=[];ok=False
        for a in (1.,.5,.25,.125,.0625,.03125):
            cand=C+a*dx;cv,_=ge(cand,False)
            mot,_=frozen_motion(ep,labels,rec,cand,T,lam*cap,False)
            am,qu=ends(cand,False);pp=ppeak(cand,False)
            row=dict(scale=a,geometry_excess=float(cv.max()),motion=mot.tolist(),amplitudes=am.tolist(),quotient=qu,pair=pp)
            trials.append(row)
            if cv.max()<ex.max()-1e-8 and mot.min()>.30125 and np.max(np.r_[am,qu]-limits)<2e-7 and pp<pmax+3e-6:
                C=cand;ok=True;break
        entry=dict(iteration=it,active=len(ex),before=float(ex.max()),predicted_positive_slack=sl,accepted=ok,trials=trials)
        hist.append(entry);print('genuine localized physical contact restoration',entry,flush=True)
        np.savez_compressed(out/'hazard-localized-period-preserving-world-controls.npz',times=T,coefficients=C,diameter_scale=lam,reference_cap=cap)
        if not ok:break
    del model,st;ref=None
    tt=np.unique(np.r_[hz,T,(np.arange(47)+.573)/47]);z=grid(59,71,.273).reshape(-1,2)
    moms=[];G=[];ell=[];ab=[];gg=[];ds=[]
    for t in tt:
        ph=phase(t,(95,107),z,(157,169));v=coeff(T,C,t)
        s=RealWorldSamples(ph,v[:-2],ph.shift+v[-2:],z)
        moms.append(physical_moments(s.o));G.append(s.worldG);ell.append(s.ell);ab.append(shear(s))
        q,_=ph.state(v[:-2],ph.shift+v[-2:],False);fc=float(q['focal']);bl=float(q['ball'])
        if t in bank or np.interp(t,hz,risk)>.999 or t in (0.,1.):
            c=contacts(PhysicalState.make(ph,v[:-2],ph.r),(151,167),t in (0.,1.))
            fc=max(fc,float(c['focal'].max()));bl=max(bl,float(c['ball'].max()))
            if t in (0.,1.):ds.append(float(c['diameter'].max()/cap))
        gg.append([fc,bl,float(q['chartdet']),float(q['Hres'])])
    m=np.array(moms);gg=np.array(gg);G,ell,ab=map(np.asarray,(G,ell,ab));res,H=wt.full_price(G,ell,ab,ref.H,ref.A)
    mot,_=frozen_motion(ep,labels,rec,C,T,lam*cap,False)
    qp=quotient(m[0],m[-1],SCALES)[0]
    re=dict(work=hist,mesh=[len(tt),len(z)],common=res,motion=mot.tolist(),initial_terminal_diameter=ds,lam=lam,
        focal=float(gg[:,0].max()),focal_time=float(tt[np.argmax(gg[:,0])]),ball=float(gg[:,1].max()),
        ball_time=float(tt[np.argmax(gg[:,1])]),endpoint=abs(abs(m[0])-abs(m[-1])).tolist(),complex_endpoint=qp,
        minimum_chart_det=float(gg[:,2].min()),maximum_hodge_residue=float(gg[:,3].max()))
    print('independent localized physical torus including all former failed times', {k:v for k,v in re.items() if k!='work'},flush=True)
    (out/'localized-period-area-and-two-signed-motions-tube-restoration.json').write_text(json.dumps(re,default=lambda x:x.item()))
    np.savez_compressed(out/'held-hazard-localized-physical-world-and-harmonic-table.npz',times=tt,geometry=gg,moments=m,site=z,common=H)
if __name__=='__main__':main()
