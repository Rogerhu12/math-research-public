"""Restore the new held focal contacts of the twelve-step harmonic-chart family, with fixed diameter cap and independent whole-tensor prices."""
from pathlib import Path
from normal_density import Samples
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
    sr=np.load(prev/'new-curvature-guard-repaired-physical-controls.npz')
    held=np.load(prev/'held-repaired-curvature-and-full-registered-tensors.npz')
    f=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');fam=Family(prev)
    old,C0,lam,cap=sr['times'],sr['coefficients'],float(sr['diameter_scale']),float(sr['reference_cap'])
    ht,g0=held['times'],held['geometry'];t1=times_at_risk(ht,g0[:,0],12,.011);t2=times_at_risk(ht,g0[:,1],12,.011)
    T=np.unique(np.r_[old,t1,t2,0.,1.]);C=np.array([coeff(old,C0,t) for t in T]);delta=C*0;ref=None
    def phase(t,work,geom,z):
        nonlocal ref
        p,ref=normal.inputs(fam,interp(t,f['times'],f['coeff']),t,work,geom,z,cap,ref);p.r=lam*cap/10
        return p
    small=grid(11,13,.379).reshape(-1,2);history=[];model=[]
    def add(ts):
        for t in ts:
            p=phase(t,(83,95),(29,33),small);st=PhysicalState.make(p,coeff(T,C,t)[:-2],p.r)
            data=contacts(st,(125,139),t==0 or t==1);model.append((float(t),p,data))
    add(T)
    # Preserve the actual dense endpoint measures through every candidate evaluation.
    mark_grid=grid(61,67,.511).reshape(-1,2);mark_phases=[]
    for t in (0.,1.):
        p=phase(t,(95,107),(17,19),mark_grid)
        mark_phases.append(p)
    def sites(t,p,state,z):
        h=coeff(T,state,t);return RealWorldSamples(p,h[:-2],p.shift+h[-2:],z)
    ends=[sites(t,p,C,mark_grid) for t,p in zip((0.,1.),mark_phases)]
    baseline,_,rr=fd.two_motions(*ends,cap,False);ids=np.unique(np.concatenate([r['labels'] for r in rr]))
    keep=mark_grid[ids]
    for r in rr:r['labels']=np.searchsorted(ids,np.asarray(r['labels'],int)).tolist()
    (out/'frozen-two-signed-dense-endpoint-measures.json').write_text(json.dumps(rr))
    np.savez_compressed(out/'actual-endpoint-labels-for-the-two-rotation-components.npz',canonical=keep,original_grid_indices=ids)
    def motions(state,der=False):
        sides=[];X=[]
        for t,p in zip((0.,1.),mark_phases):
            v=sites(t,p,state,keep);v.isfirst=(t==0.)
            v.positions=Samples(p.c,v.x,p.n,p.b).field(v.h)[:,0]@v.L.T*v.scale
            sides.append(v);X.append(v.positions)
        value=[];rows=[]
        for i,r in enumerate(rr):
            w=np.asarray(r['weights'],float);w=w/w.sum();q=np.asarray(r['labels'],int);a,b=X[0][q],X[1][q]
            ma,mb=w@a,w@b;U,d,V=np.linalg.svd(((a-ma).T*w)@(b-mb));sg=r['sign']*np.linalg.det(U@V)
            rot=(U*np.array([1.,1.,sg]))@V;tr=mb-ma@rot
            lower=float(np.sqrt(w@np.sum((a@rot+tr-b)**2,axis=1)))
            value.append(lower/(cap*lam))
            if not der:continue
            rc=dict(r,T=rot,translation=tr,lower=lower)
            row=sum(embed(fd.endpoints(*X,rc,cap*lam,side)[None,:-2],t,T) for t,side in zip((0.,1.),sides))
            rows.append(-row)
        value=np.asarray(value)
        return (value,vstack(rows,format='csr')) if der else value
    assert np.max(abs(baseline/lam-motions(C)))<5e-10 and motions(C).min()>.3015
    print('retained physical witnesses and restored baseline',len(keep),motions(C),flush=True)
    def bank(it):
        data={}
        for j,(t,p,d) in enumerate(model):
            for key in ('focal_sites','ball_pairs','diameter_pairs'):data[str(j)+'_'+key]=d[key]
        np.savez_compressed(out/('actual-physical-contact-bank-'+str(it)+'.npz'),times=[m[0] for m in model],**data)
    for i in range(6):
        if i==2:
            extra=[]
            for t in (T[:-1]+T[1:])/2:
                j=np.argmin(abs(ht-t))
                if g0[j,:2].max()>.990:extra.append(t)
            add(extra)
        if i==3:
            # Reoptimize real feet on the changed shape at all original high time knots.
            add(sorted(set(t1+t2+[0.,1.])))
        c,A=calc(model,T,C,lam,True);mo0,M=motions(C,True)
        c=np.r_[c,.302-mo0];A=vstack([A,M],format='csr');worst=c.max()
        if i in (0,2,3):bank(i)
        if worst<2e-6 and i>=3:break
        x,slack=solve(c,A,T,C.shape[1]-2);accept=False;trials=[]
        np.savez_compressed(out/('new-priced-physical-direction-'+str(i)+'.npz'),before=C,direction=x,slack=slack,times=T)
        for a in (1.,.5,.25,.125,.0625):
            cc=C.copy();cc[:,:-2]+=a*x;vv,_=calc(model,T,cc,lam,False);m=motions(cc);p=float(vv.max())
            trials.append([a,p,*m])
            if p<worst-2e-8 and m.min()>.302:
                C=cc;accept=True;break
        history.append(dict(i=i,working_contacts=len(c),initial=float(worst),linear_slack=slack,accepted=accept,trials=trials))
        np.savez_compressed(out/'signed-measure-curvature-restored-physical-controls.npz',times=T,coefficients=C,diameter_scale=lam,reference_cap=cap)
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
        signed=m.tolist(),frozen_signed=motions(C).tolist(),minimum_chart=float(F[:,3].min()),period_residual=float(F[:,2].max()),refined_contacts=hot,steps=history)
    print('independent physical tube and complete common tensor after true curvature restoration',
        {k:v for k,v in report.items() if k not in ('steps','refined_contacts')},flush=True)
    (out/'actual-frozen-endpoint-witness-and-curvature-repair-with-full-real-metric.json').write_text(json.dumps(report,default=lambda x:x.item()))
    np.savez_compressed(out/'held-signed-measure-repaired-curvature-and-full-registered-tensors.npz',times=times,z=z,geometry=F,full_G=G,common=common)
if __name__=='__main__':main()
