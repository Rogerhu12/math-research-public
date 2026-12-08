"""Restore the new held focal contacts of the twelve-step harmonic-chart family, with fixed diameter cap and independent whole-tensor prices."""
from pathlib import Path
import json
import numpy as np
import osqp
from scipy.sparse import csr_matrix,hstack,vstack,eye,diags,kron
from scipy.optimize import linprog
from spectral_exchange import contact_rows,PhysicalState,contacts,Family,normal,interp,prior,grid,RealWorldSamples,shear,wt,fd,pair_peaks

def times_at_risk(t,v,n=10,sep=.013):
    selected=[]
    for j in np.argsort(-v):
        if v[j]<.989:break
        if not selected or min(abs(float(t[j])-x) for x in selected)>sep:selected.append(float(t[j]))
        if len(selected)==n:break
    return selected

def coeff(T,C,t):
    return prior.local(C,T,t)

def embed(row,t,T):
    j=np.clip(np.searchsorted(T,t,side='right')-1,0,len(T)-2);a=(t-T[j])/(T[j+1]-T[j]);rs=[]
    if j:rs.append(csr_matrix((len(row),j*row.shape[1])))
    rs.extend([csr_matrix((1-a)*row),csr_matrix(a*row)])
    if j+2<len(T):rs.append(csr_matrix((len(row),(len(T)-j-2)*row.shape[1])))
    return hstack(rs,format='csr')

def dimensions(data):
    return [len(data[x]) for x in ('focal_sites','ball_pairs','diameter_pairs')]

def compress(v,J,data,t,lam):
    nf,nb,nd=dimensions(data);target=np.r_[np.full(nf,.9964),np.full(nb,.9964)]
    G=v[:nf+nb];A=J[:len(G),:-2] if J is not None else None
    if nd:
        if t==0:
            target=np.r_[target,np.full(nd,.99960*lam)];G=np.r_[G,v[-nd:]]
            if J is not None:A=np.vstack([A,J[-nd:,:-2]])
        elif t==1:
            i=np.argmax(v[-nd:]);target=np.r_[target,-1.025*lam];G=np.r_[G,-v[-nd:][i]]
            if J is not None:A=np.vstack([A,-J[-nd:,:-2][i]])
    return G-target,A

def calc(model,T,C,lam,rows):
    val=[];blocks=[]
    for t,p,d in model:
        h=coeff(T,C,t)[:-2];r=contact_rows(p,h,d,rows)
        v,J=r if rows else (r,None);c,a=compress(v,J,d,t,lam);val.extend(c)
        if rows:blocks.append(embed(a,t,T))
    return np.array(val),vstack(blocks,format='csr') if rows else None

def solve(c,A,T,k):
    n=A.shape[1];row=hstack([A,-np.ones((len(c),1))],format='csr')
    lp=linprog(np.r_[np.zeros(n),1.],A_ub=row,b_ub=-c,bounds=[(-.0028,.0028)]*n+[(0.,.1)],method='highs')
    if not lp.success:raise ArithmeticError(lp.message)
    slack=float(lp.x[-1])+8e-8;D=diags([-np.ones(len(T)-1),np.ones(len(T)-1)],[0,1],shape=(len(T)-1,len(T)))
    B=kron(D,eye(k),format='csr');P=eye(n,format='csc')+.32*(B.T@B).tocsc()
    Q=vstack([A,eye(n)],format='csc');q=osqp.OSQP();q.setup(P=P,q=np.zeros(n),A=Q,
        l=np.r_[np.full(len(c),-np.inf),np.full(n,-.0028)],u=np.r_[slack-c,np.full(n,.0028)],
        eps_abs=2e-8,eps_rel=2e-8,max_iter=18000,verbose=False,polishing=True)
    q.warm_start(x=lp.x[:-1]);ans=q.solve()
    x=ans.x if ans.x is not None and ans.info.status_val in (1,2) else lp.x[:-1]
    return x.reshape(len(T),k),slack

def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    sr=np.load(prev/'physical-three-gram-bundle-exchange-controls.npz')
    held=np.load(prev/'held-offgrid-world-Grams-and-common-field.npz')
    f=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');fam=Family(prev)
    old,C0,lam,cap=sr['times'],sr['coefficients'],float(sr['diameter_scale']),float(sr['reference_cap'])
    ht,g0=held['times'],held['geometry'];t1=times_at_risk(ht,g0[:,0]);t2=times_at_risk(ht,g0[:,1])
    T=np.unique(np.r_[old,t1,t2,0.,1.]);C=np.array([coeff(old,C0,t) for t in T]);delta=C*0;ref=None
    def phase(t,work,geom,z):
        nonlocal ref
        p,ref=normal.inputs(fam,interp(t,f['times'],f['coeff']),t,work,geom,z,cap,ref);p.r=lam*cap/10
        return p
    small=grid(11,13,.379).reshape(-1,2);history=[];model=[]
    def add(ts):
        for t in ts:
            p=phase(t,(83,95),(29,33),small);st=PhysicalState.make(p,coeff(T,C,t)[:-2],p.r)
            data=contacts(st,(117,131),t==0 or t==1);model.append((float(t),p,data))
    add(T)
    def motions(C):
        mo=[]
        for t in (0.,1.):
            p=next(p for tt,p,d in model if tt==t);h=coeff(T,C,t);mo.append(RealWorldSamples(p,h[:-2],p.shift+h[-2:],small))
        return fd.two_motions(*mo,cap,False)[0]/lam
    for i in range(5):
        if i==2:
            extra=[]
            for t in (T[:-1]+T[1:])/2:
                j=np.argmin(abs(ht-t))
                if g0[j,:2].max()>.990:extra.append(t)
            add(extra)
        if i==3:
            # Reoptimize real feet on the changed shape at all original high time knots.
            add(sorted(set(t1+t2+[0.,1.])))
        c,A=calc(model,T,C,lam,True);worst=c.max()
        if worst<2e-6 and i>=3:break
        x,slack=solve(c,A,T,C.shape[1]-2);accept=False;trials=[]
        for a in (1.,.5,.25,.125,.0625):
            cc=C.copy();cc[:,:-2]+=a*x;vv,_=calc(model,T,cc,lam,False);m=motions(cc);p=float(vv.max())
            trials.append([a,p,*m])
            if p<worst-2e-8 and m.min()>.3015:
                C=cc;accept=True;break
        history.append(dict(i=i,working_contacts=len(c),initial=float(worst),linear_slack=slack,accepted=accept,trials=trials))
        np.savez_compressed(out/'new-curvature-guard-repaired-physical-controls.npz',times=T,coefficients=C,diameter_scale=lam,reference_cap=cap)
        print('new actual localized curvature repair on the twelve-step physical field',history[-1],flush=True)
    del model
    times=np.unique(np.r_[ht,(np.arange(59)+.391)/59,T]);z=grid(61,67,.511).reshape(-1,2);ref=None
    G=[];E=[];B=[];F=[];mo=[];ds=[];hot=[]
    for t in times:
        p=phase(t,(95,107),(151,163),z);v=coeff(T,C,t);ss=RealWorldSamples(p,v[:-2],p.shift+v[-2:],z)
        st,_=p.state(v[:-2],p.shift+v[-2:],False);g=[st['focal'],st['ball'],st['Hres'],st['chartdet']]
        if t in t1 or t in t2 or t in (0.,1.):
            state=PhysicalState.make(p,v[:-2],p.r);d=contacts(state,(141,153),t in (0.,1.));g[0]=max(g[0],d['focal'].max());g[1]=max(g[1],d['ball'].max())
            hot.append([float(t),float(g[0]),float(g[1])])
            if t in (0.,1.):ds.append(float(d['diameter'].max()/cap));mo.append(ss)
        F.append(g);G.append(ss.worldG);E.append(ss.ell);B.append(shear(ss))
    G,E,B,F=map(np.array,(G,E,B,F));bulk,common=wt.full_price(G,E,B,ref.H,ref.A)
    peaks=np.concatenate([pair_peaks(E[:,ii],B[:,ii])[0] for ii in np.array_split(np.arange(len(z)),10)])
    m=fd.two_motions(*mo,cap,False)[0]/lam;worst=int(np.argmax(F[:,0]))
    report=dict(held_times=len(times),held_material=len(z),knots=len(T),actual=bulk,pair=float(peaks.max()),focal=float(F[worst,0]),focal_time=float(times[worst]),
        ball=float(F[:,1].max()),diameter_scales=ds,lambda_D0=lam,necessary_actual_diameter_focal=float(F[worst,0]*ds[0]/lam),
        signed=m.tolist(),minimum_chart=float(F[:,3].min()),period_residual=float(F[:,2].max()),refined_contacts=hot,steps=history)
    print('independent physical tube and complete common tensor after true curvature restoration',
        {k:v for k,v in report.items() if k not in ('steps','refined_contacts')},flush=True)
    (out/'localized-curvature-repair-and-complete-real-metric-report.json').write_text(json.dumps(report,default=lambda x:x.item()))
    np.savez_compressed(out/'held-repaired-curvature-and-full-registered-tensors.npz',times=times,z=z,geometry=F,full_G=G,common=common)
if __name__=='__main__':main()
