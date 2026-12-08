"""Price true max-eigenvalue contact steps with Hodge, area, focal, ball, diameter and both motion restrictions on the original thick family."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import csr_matrix,bmat,vstack,eye
from scipy.optimize import linprog
import osqp
from covector_rows import Fourier,gram_direct,gram_columns,hodge_rows,retained_pairs,geometric_rows,world_columns,frame
from covector_world import World,material,array,vector_jet
from shared_covector import prices,signed,pack
from return_jets import PeriodAreaReturn,Retract,invariants
from density_mob import Family
from class_reserve import interp

def clock(kn,t):
    i=np.clip(np.searchsorted(kn,t,side='right')-1,0,len(kn)-2);a=(t-kn[i])/(kn[i+1]-kn[i])
    return [(j,w) for j,w in [(i,1-a),(i+1,a)] if w>0]

def expand(J,t,kn,k):
    J=np.atleast_2d(J);w=dict(clock(kn,t));Z=csr_matrix((len(J),k))
    return bmat([[csr_matrix(J[:,:2*k])]+[csr_matrix(w[i]*J[:,2*k:]) if i in w else Z for i in range(len(kn))]],format='csr')

def local(C,t,kn):
    return np.r_[C[:2].ravel(),sum(w*C[i+2] for i,w in clock(kn,t))]

def velocity(w,z,basis,coeff):
    W=w.jets(z);B=basis.jets(z);c=coeff.reshape(3,-1)
    A={i:val@c[:2].T for i,val in B.items()};f={i:val@c[2:, :].T for i,val in B.items()}
    return array(W),array(vector_jet(W,A,f))

def marked_rows(w0,w1,rec,labs,basis,cap,kn):
    rows=[];vals=[]
    for rr in rec:
        ids=rr['labels'];ww=np.asarray(rr['weights'],dtype=float);ww=ww/ww.sum();x,V=world_columns(w0,labs[ids],basis);y,U=world_columns(w1,labs[ids],basis)
        x=x[:,0];y=y[:,0];x=x-ww@x;y=y-ww@y;M=(x.T*ww)@y
        l,d,r=np.linalg.svd(M);sg=rr['sign']*np.linalg.det(l@r);R=(l*np.array([1.,1.,sg]))@r
        diff=y-x@R;norm=np.sqrt(ww@((diff*diff).sum(1)));p=ww[:,None]*diff/(norm*cap)
        g0=-np.einsum('pi,phi->h',p@R.T,V[:,0]);g1=np.einsum('pi,phi->h',p,U[:,0])
        vals.append(.31-norm/cap);rows.append(-expand(g0,0.,kn,basis.size)-expand(g1,1.,kn,basis.size))
    return np.array(vals),vstack(rows,format='csr')

def solve(fam,pa,basis,kn,work,world,geo,cap,rec,labs):
    sh=(57,65);z=material(sh,.285);k=basis.size;C=[];M=[];E=[];gr=[];shapes=[]
    for t in work:
        w=world(t);W=w.jets(z,False);G,J=gram_direct(W,basis,z)
        raw=array(W);val,o=invariants(raw,sh);E.append(expand(hodge_rows(o,J),t,kn,k));gr.append(G)
    gr=np.array(gr);peak,ii,jj,vec=retained_pairs(gr);idx=np.argsort(-peak)[:1200];rr=[];cc=[];vv=[]
    for i,t in enumerate(work):
        w=world(t);use=idx[(ii[idx]==i)|(jj[idx]==i)]
        if len(use):
            g,J=gram_direct(w.jets(z[use],False),basis,z[use]);v=vec[use]
            dl=np.einsum('pi,pijh,pj->ph',v,J,v)/np.einsum('pi,pij,pj->p',v,g,v)[:,None]
            dl*=np.where(ii[use]==i,1.,-1.)[:,None]
            a=expand(dl,t,kn,k).tocoo();idmap={x:j for j,x in enumerate(idx)}
            rr.extend([idmap[use[j]] for j in a.row]);cc.extend(a.col);vv.extend(a.data)
        s,A=geometric_rows(w,geo,basis,cap,-1 if t==0 else 1 if t==1 else 0)
        C.extend(s);M.append(expand(A,t,kn,k))
    mv,mg=marked_rows(world(0.),world(1.),rec,labs,basis,cap,kn);C.extend(mv);M.append(mg)
    C=np.array(C);A=vstack(M,format='csr');He=vstack(E,format='csr');n=A.shape[1]
    B=csr_matrix((vv,(rr,cc)),shape=(len(idx),n))
    row=bmat([[A,csr_matrix((len(C),1))],[B,csr_matrix(-np.ones((len(idx),1)))]],format='csr')
    # A small excess can arise from working geometry; retain the actual original geometry at such rows.
    geo_rhs=np.maximum(-C,0.);rhs=np.r_[geo_rhs,peak.max()-peak[idx]]
    eq=bmat([[He,csr_matrix((He.shape[0],1))]],format='csr')
    lp=linprog(np.r_[np.zeros(n),1.],A_ub=row,b_ub=rhs,A_eq=eq,b_eq=np.zeros(He.shape[0]),
               bounds=[(-.006,.006)]*n+[(-.5,0.)],method='highs')
    if not lp.success:raise ArithmeticError(str(lp.message))
    best=lp.x[-1];bound=rhs-row[:,-1].toarray().ravel()*(best+.025*abs(best)+2e-7)
    cons=vstack([row[:,:-1],He,eye(n)],format='csc')
    qp=osqp.OSQP();qp.setup(P=eye(n,format='csc'),q=np.zeros(n),A=cons,
        l=np.r_[np.full(len(bound),-np.inf),np.zeros(He.shape[0]),np.full(n,-.006)],
        u=np.r_[bound,np.zeros(He.shape[0]),np.full(n,.006)],eps_abs=2e-7,eps_rel=1e-7,max_iter=10000,verbose=False)
    qp.warm_start(x=lp.x[:-1]);x=qp.solve();coef=x.x if x.x is not None and x.info.status_val in (1,2) else lp.x[:-1]
    diag=dict(original_peak=float(peak.max()),best_linear_change=float(best),retained_prediction=float((peak[idx]+B@coef).max()-peak.max()),
            period_area_tangent=float(np.abs(He@coef).max()),variables=n,physical_constraints=len(C),physical_original_peak=float(C.max()))
    return coef.reshape(-1,k),diag

def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True);fam=Family(prev)
    data=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');ct,cc,cap=data['times'],data['coeff'],float(data['diameter_cap'])
    labs=np.load(prev/'retained-canonical-witness-labels.npz')['labels'];rec=json.loads((prev/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
    cache={};H=None;A=None
    def world(t):
        nonlocal H,A
        if float(t) not in cache:
            w=World(fam,t,interp(t,ct,cc),H,A);H=w.ref_H;A=w.ref_area;cache[float(t)]=w
        return cache[float(t)]
    kn=np.linspace(0,1,15);work=np.linspace(0,1,29);basis=Fourier(4);zg=material((103,111),.274)
    C,diag=solve(fam,cc,basis,kn,work,world,zg,cap,rec,labs)
    print('physical covector and normal simultaneous constraints and exact worst spectrum',diag,flush=True)
    np.savez_compressed(out/'physical-spectral-covector-normal-control.npz',knots=kn,coefficients=C,wave=basis.wave)
    ht=np.unique(np.r_[work,(np.arange(47)+.243)/47]);sh=(65,73);hi=(83,91);base=material(sh,.383)
    z=material(hi,.471);gz=material((121,131),.317);steps=np.array([0.,.0625,.1875,.375,.625,1.])
    G=[[] for _ in steps];ge=[[] for _ in steps];mk=[[] for _ in steps];returns=[];summ=[];hproj=0.;trls=[]
    for t in ht:
        w=world(t);coef=local(C,t,kn);Y,V=velocity(w,base,basis,coef);pr=PeriodAreaReturn(Y,V,w.form.b,w.scale,sh)
        hproj=max(hproj,float(np.max(abs(pr.d0))))
        def first(xx):
            y,v=velocity(w,xx,basis,coef);_,u=Retract(y,w.form.b,w.scale).apply(np.zeros(6),pr.cdir[:,None]);return y,v+u[0]
        yh,ph=first(z);yg,pg=first(gz);h0,oh=invariants(yh,hi)
        if t in (0.,1.):ym,pm=first(labs)
        at=[]
        for i,s in enumerate(steps):
            con,r,nit=pr.return_to_target(Y+s*pr.V,w.form.b,w.scale)
            W=Retract(yh+s*ph,w.form.b,w.scale).apply(con);Vg=Retract(yg+s*pg,w.form.b,w.scale).apply(con)
            T=W[:,1:3];G[i].append(T@T.swapaxes(1,2));ge[i].append(prices(Vg,cap/10,t in (0.,1.)))
            v,_=invariants(W,hi);at.append([np.max(abs(v-h0)),np.max(abs(r)),*con])
            if t in (0.,1.):mk[i].append(Retract(ym+s*pm,w.form.b,w.scale).apply(con)[:,0])
        returns.append(at);trls.append(pr.cdir)
    ret=np.array(returns);ge=np.array(ge);ids=np.flatnonzero((ht==0)|(ht==1))
    for i,s in enumerate(steps):
        a=np.array(G[i]);Q=np.linalg.inv(np.linalg.cholesky(a.mean(0)));v=np.linalg.eigvalsh(Q@a@Q.swapaxes(-1,-2))
        peak=max(retained_pairs(a[:,idx])[0].max() for idx in np.array_split(np.arange(a.shape[1]),10))
        r=dict(step=float(s),all_pair_peak=float(peak),spectrum=[float(v.min()),float(v.max())],focal=float(ge[i,:,0].max()),
            ball=float(ge[i,:,1].max()),diameter=ge[i,ids,2].tolist(),signed=(np.array(signed(*mk[i],rec))/cap).tolist(),
            work_return=float(ret[:,i,1].max()),independent_return=float(ret[:,i,0].max()))
        summ.append(r);print('held calibrated full tensor spectral step on original true thick carrier',r,flush=True)
    np.savez_compressed(out/'actual-spectral-covector-projectors-and-implicit-affine-returns.npz',times=ht,steps=steps,implicit=ret,first_order=trls,geometry=ge)
    (out/'held-covector-spectral-and-retracted-physical-results.json').write_text(json.dumps(dict(model=diag,held=len(ht),original_known_tangent_finite_error=hproj,rows=summ)))
if __name__=='__main__':main()
