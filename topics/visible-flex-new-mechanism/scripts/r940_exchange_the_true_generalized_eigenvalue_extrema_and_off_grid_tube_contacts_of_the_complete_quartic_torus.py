"""Reduce the genuine worst two-time relative metric eigenvalue while retaining true material rolling-ball and focal contacts."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,bmat,vstack,eye,csc_matrix
import osqp
from class_reserve import interp
from density_mob import Family
from harmonic_world import grid
from registered_contacts import PhysicalState,contacts
from actual_contacts import contact_rows
from real_chart import RealWorldSamples
from tensor_load import shear
from tensor_jac import columns
import full_gn as core
import whole_tensor_direction as wt
import free_density_world as prior
import free_harmonic_density as fd
import normal_density as normal

OLD_DIAM=prior.diameter

def unpack(bank,index):
    return {k:bank[str(index)+'_'+k] for k in ('focal_sites','ball_pairs','diameter_pairs')}

def bind(ph,data):
    base=ph.state
    def state(h,shift,der,marks=False):
        old=base(h,shift,der,marks)
        got=contact_rows(ph,h,data,der)
        vv,dx=got if der else (got,None)
        nf=len(data['focal_sites']);nb=len(data['ball_pairs'])
        old[0]['focal']=max(old[0]['focal'],vv[:nf].max())
        old[0]['ball']=max(old[0]['ball'],vv[nf:nf+nb].max())
        ph.endpoint_contacts=(vv[nf+nb:],dx[nf+nb:] if der else None)
        if not der:return old
        return old[0],old[1],np.r_[old[2],vv[:nf+nb]],np.vstack([old[3],dx[:nf+nb]])
    ph.state=state

def diameter(ph,h,sample,der):
    old=OLD_DIAM(ph,h,sample,der);extra=getattr(ph,'endpoint_contacts',(np.array([]),None))
    if not len(extra[0]):return old
    if not der:return max(old,float(extra[0].max()))
    return max(old[0],float(extra[0].max())),np.r_[old[1],extra[0]],np.vstack([old[2],extra[1]])

def pair_peaks(E,ab):
    nt,nz=E.shape;c=np.sqrt(1+np.sum(ab**2,axis=-1));best=np.zeros(nz);hi=np.zeros(nz,int);lo=np.zeros(nz,int)
    for i in range(nt):
        for j in range(i):
            # 2*sinh(distance/2) is the Lorentz chord between the two determinant-one forms.
            dab=ab[i]-ab[j];ch=np.maximum(0.,(dab*dab).sum(-1)-(c[i]-c[j])**2)
            d=abs(E[i]-E[j])+2*np.arcsinh(.5*np.sqrt(ch));take=d>best;forward=E[i]>E[j]
            best[take]=d[take];hi[take]=np.where(forward[take],i,j);lo[take]=np.where(forward[take],j,i)
    return best,hi,lo

def metrics(samples,beta=18.,gamma=11.,fourth=.13,loads=False):
    q,grad,center=wt.full_objective(samples,beta,gamma,fourth,loads)
    E=np.array([s.ell for s in samples]);ab=np.array([shear(s) for s in samples])
    d,hi,lo=pair_peaks(E,ab);q['pair_peak']=float(d.max())
    if loads:metrics.saved=E,ab,d,hi,lo
    return q,grad,center

def spectral_rows(st,C,T,z):
    E,ab,d,hi,lo=metrics.saved
    use=np.argsort(-d)[:min(850,len(d))];nz=len(use);pa=np.arange(nz)
    c=np.sqrt(1+(ab**2).sum(-1));S=np.empty((*c.shape,2,2))
    S[:,:,0,0]=c+ab[:,:,0];S[:,:,1,1]=c-ab[:,:,0];S[:,:,0,1]=S[:,:,1,0]=ab[:,:,1]
    h=hi[use];l=lo[use];k=d[use]-(E[h,use]-E[l,use]);M=S[h,use]-np.exp(k)[:,None,None]*S[l,use]
    a=M[pa,np.argmax(np.linalg.norm(M,axis=2),axis=1)];length=np.linalg.norm(a,axis=1)
    v=np.stack([-a[:,1],a[:,0]],axis=1)/np.maximum(length[:,None],1.e-14)
    v[length<1e-14]=[1.,0.]
    slope=np.c_[v[:,0]**2-v[:,1]**2,2*v[:,0]*v[:,1]]
    rows=csr_matrix((nz,C.size))
    for i,ph in enumerate(st):
        ids=np.flatnonzero((h==i)|(l==i))
        if not len(ids):continue
        material=use[ids];coef=prior.local(C,T,ph.t)
        ss=RealWorldSamples(ph,coef[:-2],ph.shift+coef[-2:],z[material]);J=columns(ss)
        b=ab[i,material];cs=c[i,material];m=slope[ids]
        dl=(m+b/cs[:,None])/(cs+(b*m).sum(1))[:,None]
        dr=J[:,0]+np.einsum('pa,pah->ph',dl,J[:,1:])
        dr*=np.where(h[ids]==i,1.,-1.)[:,None]
        exp=prior.expand(dr,T,ph.t).tocoo()
        rows+=csr_matrix((exp.data,(ids[exp.row],exp.col)),shape=rows.shape)
    checkvals=E[h,use]-E[l,use]+np.log(np.einsum('ai,aij,aj->a',v,S[h,use],v)/np.einsum('ai,aij,aj->a',v,S[l,use],v))
    assert abs(checkvals-d[use]).max()<1e-8
    return rows,d[use]

def lp_direction(A,c,C,trust,peaks=None,current=0.):
    size=A.shape[1];bb=np.full(size,trust)
    bb[:-1].reshape(C.shape)[:,-2:]*=1.4
    if peaks is None:
        rows=bmat([[A,csr_matrix(-np.ones((len(c),1)))]],format='csr')
        rhs=-c;bounds=[(-b,b) for b in bb]+[(0.,None)]
    else:
        B,v=peaks;rows=vstack([bmat([[A,csr_matrix((len(c),1))]]),
            bmat([[B,csr_matrix((len(v),1)),csr_matrix(-np.ones((len(v),1)))]])],format='csr')
        rhs=np.r_[-c,current-v];bounds=[(-b,b) for b in bb]+[(-.12,0.)]
    sol=linprog(np.r_[np.zeros(size),1.],A_ub=rows,b_ub=rhs,bounds=bounds,method='highs')
    if not sol.success:return sol
    # Select a small physical motion on the near-optimal LP face, including the many inactive spatial controls.
    t=sol.x[-1]
    t=t+max(2e-7,.025*abs(t))
    M=rows[:,:-1].tocsc();ub=rhs-rows[:,-1].toarray().ravel()*t
    constr=vstack([M,eye(size)],format='csc');qp=osqp.OSQP()
    qp.setup(P=eye(size,format='csc'),q=np.zeros(size),A=constr,l=np.r_[np.full(len(ub),-np.inf),-bb],
             u=np.r_[ub,bb],eps_abs=2e-7,eps_rel=2e-7,max_iter=6000,verbose=False)
    qp.warm_start(x=sol.x[:-1]);pr=qp.solve()
    if pr.x is not None and pr.info.status_val in (1,2):
        sol.x=np.r_[pr.x,t]
    return sol

def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True);fam=Family(prev)
    ctrl=np.load(prev/'all-three-physical-gram-gauss-newton-controls.npz')
    base=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz')
    held=np.load(prev/'held-whole-three-gram-and-one-common-metric.npz')
    bank=np.load(prev/'three-gram-off-grid-exchange-constraints.npz')
    T,C,lam,cap=ctrl['times'],ctrl['coefficients'],float(ctrl['diameter_scale']),float(ctrl['reference_cap'])
    old=C.copy();oldlam=lam;tb=bank['times'];ct,cc=base['times'],base['coeff']
    hmax=np.ptp(held['ell'],axis=0);keep=np.argsort(-hmax)[:160];z=np.vstack([grid(43,49,.337).reshape(-1,2),held['z'][keep]])
    clock=np.unique(np.r_[T,(T[1:]+T[:-1])/2,tb]);states=prior.timeold.states(fam,ct,cc,cap,clock,(61,69),(123,131),z)
    for ph in states:bind(ph,unpack(bank,int(np.argmin(abs(tb-ph.t)))))
    prior.diameter=diameter;fd.HarmonicSamples=RealWorldSamples;fd.range_objective=metrics
    logs=[];trust=.0018;first=core.dynamic(states,C,T,z,lam)
    print('off-grid exchange initial physical field',first,flush=True)
    for step in range(12):
        cur,_,c,A=core.dynamic(states,C,T,z,lam,True);phase1=cur['excess']>2.e-7
        peaks=None if phase1 else spectral_rows(states,C,T,z)
        solve=lp_direction(A,c,C,trust,peaks,cur['pair_peak']);changed=False
        if solve.success:
            dc=solve.x[:-2].reshape(C.shape);dl=solve.x[-2]
            for alpha in (1.,.5,.25,.125,.0625,.03125):
                try:trial=core.dynamic(states,C+alpha*dc,T,z,lam+alpha*dl)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
                good=trial['excess']<cur['excess']-1e-8 if phase1 else trial['excess']<=2e-7 and trial['pair_peak']<cur['pair_peak']-1e-7
                if good and min(trial['macro'])>.3001:
                    logs.append([step,alpha,phase1,trial]);C+=alpha*dc;lam+=alpha*dl;changed=True
                    print('retained geometric and spectral exchange',logs[-1],flush=True);break
        trust=min(.003,trust*1.12) if changed else trust*.55
        np.savez_compressed(out/'physical-three-gram-bundle-exchange-controls.npz',times=T,coefficients=C,diameter_scale=lam,reference_cap=cap)
    del states;ht=np.unique(np.r_[held['times'],(np.arange(53)+.271)/53,tb]);zh=grid(69,75,.477).reshape(-1,2);ref=None
    G=[];E=[];B=[];F=[];marks=[];di=[]
    for t in ht:
        ph,ref=normal.inputs(fam,interp(t,ct,cc),t,(91,103),(149,157),zh,cap,ref)
        ph.r=lam*cap/10;v=prior.local(C,T,t);ss=RealWorldSamples(ph,v[:-2],ph.shift+v[-2:],zh)
        data=unpack(bank,int(np.argmin(abs(tb-t))));bind(ph,data)
        g,_=ph.state(v[:-2],ph.shift+v[-2:],False);F.append([g['focal'],g['ball'],g['Hres'],g['chartdet']])
        G.append(ss.worldG);E.append(ss.ell);B.append(shear(ss))
        if t in (0.,1.):marks.append(ss);di.append(diameter(ph,v[:-2],ss,False))
    G=np.array(G);E=np.array(E);B=np.array(B);F=np.array(F)
    result,common=wt.full_price(G,E,B,ref.H,ref.A)
    # The full comparison on more than two hundred phases is pointwise inexpensive in spatial batches.
    pair=np.concatenate([pair_peaks(E[:,idx],B[:,idx])[0] for idx in np.array_split(np.arange(len(zh)),12)])
    motion=fd.two_motions(*marks,cap,False)[0]/lam
    report=dict(first=first,directions=len(logs),held=len(ht),actual=result,maximum_two_time_log=float(pair.max()),
        signed=motion.tolist(),diameter_scale=lam,diameters=di,focal=float(F[:,0].max()),ball=float(F[:,1].max()),
        min_chart=float(F[:,3].min()),max_period=float(F[:,2].max()),working_events=logs)
    print('all actual generalized spectra and physical constraints after exchange',{k:v for k,v in report.items() if k!='working_events'},flush=True)
    (out/'actual-physical-generalized-eigenvalue-and-contact-exchange.json').write_text(json.dumps(report,default=lambda a:a.item()))
    np.savez_compressed(out/'held-offgrid-world-Grams-and-common-field.npz',times=ht,z=zh,common=common,all_G=G,ell=E,geometry=F)
if __name__=='__main__':main()
