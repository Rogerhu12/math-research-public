"""Reduce a genuine full three-Gram Gauss-Newton model subject to the actual normal-ball, period and motion differentials."""
import numpy as np
import osqp
from scipy.sparse import csc_matrix,coo_matrix,triu,vstack,hstack,eye
from scipy.optimize import linprog
from full_spline_active_program import temporal_support
from joint_world_and_material_rows import DIM

def correction(rows,motion,stations,ts,nodes,vref,directions,trust):
    n=len(nodes);rh=8;D=np.zeros((n,DIM,rh))
    D[:,:,0]=directions[0];D[:,:,1]=directions[1]
    pk=max(v[0].max() for _,v,_ in rows)
    hall=np.stack([v[3] for _,v,_ in rows]);hmean=np.mean(hall,axis=0);hend=.5*(hall[0]+hall[-1])
    singular=[]
    for t,(sup,(e,g,d,h),(de,dg,dd,dh)) in enumerate(rows):
        a=(h-vref);i=np.argmax(abs(a));raw=[-np.sign(a[i])*dh[i]]
        hot=np.flatnonzero(g>=max(.988,g.max()-.009))
        raw.append(-np.sum((.05+np.maximum(0,g[hot]-.985)[:,None])*dg[hot]/np.maximum(1e-12,np.linalg.norm(dg[hot],axis=1))[:,None],axis=0) if len(hot) else np.zeros(DIM))
        ind=np.flatnonzero(e>=max(.65*pk,e.max()-.05));raw.append(-np.mean(de[ind],axis=0) if len(ind) else np.zeros(DIM))
        # The harmonic matrix at one time has two independent moduli. Compute
        # the actual singular vectors here, not an inverse of repeated classes.
        U,sv,V=np.linalg.svd(dh,full_matrices=False)
        rank=min(2,int(np.sum(sv>max(1e-9,1e-5*sv[0]))))
        singular.append(sv[:3].tolist())
        def correct(target):
            return V[:rank].T@((U[:,:rank].T@(target-h))/sv[:rank]) if rank else np.zeros(DIM)
        extra=[correct(hmean),correct(hend) if t in (0,len(rows)-1) else correct(vref)]
        for k,w in sup.items():
            for j,x in zip((2,3,4,6,7),raw+extra):D[k,:,j]+=w*x/max(1e-10,np.linalg.norm(x))
    for x,a,b,lim in motion:
        if x<lim+.04:
            D[0,:,5]+=a/max(1e-10,np.linalg.norm(a))
            D[-1,:,5]+=b/max(1e-10,np.linalg.norm(b))
    for k in range(n):
        for j in range(rh):D[k,:,j]*=trust/max(1e-12,np.max(abs(D[k,:,j])))
    m=len(vref);nd=n*rh;em=nd;hm=em+1;sp=hm+1;sl=sp+1;diam=sl+1;lo=diam+1;hi=lo+m;ab=hi+m;nv=ab+nd
    P=np.eye(nv)*1e-10;c=np.zeros(nv);c[[em,hm,sp,sl]]=[.30,.48,.15,85.]
    rr=[];cc=[];vv=[];lower=[];upper=[]
    def row(cols,vals,l,u):
        j=len(upper);nz=np.flatnonzero(vals)
        rr.extend([j]*len(nz));cc.extend(np.asarray(cols)[nz]);vv.extend(np.asarray(vals)[nz])
        lower.append(l);upper.append(u)
    def le(ix,x,tail,z):
        row(np.r_[ix,[j for j,_ in tail]].astype(int),np.r_[x,[a for _,a in tail]],-np.inf,z)
    qmass=stations[0].mass
    times=np.array([st.t for st in stations]);wt=np.diff(np.r_[0.,.5*(times[1:]+times[:-1]),1.])
    gm=max(q[1].max() for _,q,_ in rows);limit=min(.99925,max(.99835,gm-.00043))
    db=rows[0][1][2].max()
    peakH=max(np.max(abs(q[3]-vref)) for _,q,_ in rows)
    harray=np.stack([q[3] for _,q,_ in rows]);spread=np.ptp(harray,axis=0).max()
    weighted0=0;period_maps=[]
    for i,((sup,(e,g,d,h),loads),st) in enumerate(zip(rows,stations)):
        idx=np.array([k*rh+j for k in sup for j in range(rh)])
        cols=np.column_stack([w*D[k,:,j] for k,w in sup.items() for j in range(rh)])
        # This is the actual weighted full least-squares objective in the joined directions.
        res=st.res.ravel();w=np.repeat(qmass*(1+3*(np.linalg.norm(st.res,axis=1)/max(.01,pk))**4),3)*wt[i]
        J=np.column_stack([st.act(v).ravel() for v in cols.T])
        P[np.ix_(idx,idx)]+=2*(J.T*w)@J
        c[idx]+=2*J.T@(w*res);weighted0+=w@(res*res)
        a,b,z,f=[G@cols for G in loads]
        rowmap=np.zeros((m,nd));rowmap[:,idx]=f;period_maps.append(rowmap)
        for val,u in zip(e,a):le(idx,u,[(em,-1.)],-val)
        for val,u in zip(g,b):le(idx,u,[(diam,val),(sl,-1.)],limit-val)
        if i==0:
            for val,u in zip(d,z):le(idx,u/db,[(diam,-1.)],1-val/db)
        for j,(val,u) in enumerate(zip(h,f)):
            le(idx,u,[(hm,-1.)],vref[j]-val);le(idx,-u,[(hm,-1.)],val-vref[j])
            le(idx,u,[(hi+j,-1.)],-val);le(idx,-u,[(lo+j,1.)],val)
    # Include all class residuals, their temporal variance and the two-ends
    # discrepancy in the actual quadratic, in addition to the extreme cuts.
    ph=np.stack(period_maps);meanH=wt@harray;meanJ=np.einsum('t,tmj->mj',wt,ph)
    phw=ph*np.sqrt(wt[:,None,None]/m)
    X=phw.reshape(-1,nd);w=((harray-vref)*np.sqrt(wt[:,None]/m)).ravel()
    P[:nd,:nd]+=2*X.T@X;c[:nd]+=2*X.T@w
    X=((ph-meanJ)*np.sqrt(wt[:,None,None]/m)).reshape(-1,nd);w=((harray-meanH)*np.sqrt(wt[:,None]/m)).ravel()
    P[:nd,:nd]+=1.28*X.T@X;c[:nd]+=1.28*X.T@w
    E=ph[-1]-ph[0];fend=harray[-1]-harray[0];bound=float(np.max(abs(fend)))+1e-8
    P[:nd,:nd]+=2.88*E.T@E/m;c[:nd]+=2.88*E.T@fend/m
    for x,a in zip(E,fend):
        ix=np.flatnonzero(x)
        row(ix,x[ix],-bound-a,bound-a)
    for j in range(m):le([],[],[(hi+j,1.),(lo+j,-1.),(sp,-1.)],0.)
    for mag,a,b,lim in motion:
        idx=np.r_[np.arange(rh),nd-rh+np.arange(rh)]
        le(idx,np.r_[-a@D[0],-b@D[-1]],[(diam,lim)],mag-lim)
    for k in range(n):
        idx=k*rh+np.arange(rh);row(ab+idx,np.ones(rh),0,1)
        for j in idx:
            le([j],[1.],[(ab+j,-1.)],0.);le([j],[-1.],[(ab+j,-1.)],0.)
    for j,l,u in [(em,0,pk+1e-8),(hm,0,peakH+1e-8),(sp,0,spread+1e-8),(sl,0,max(0,gm-limit)+1e-6),(diam,-.01,.01)]:
        row([j],[1.],l,u)
    A=coo_matrix((vv,(rr,cc)),shape=(len(upper),nv)).tocsc()
    solver=osqp.OSQP();solver.setup(P=triu(csc_matrix(P),format='csc'),q=c,A=A,l=np.array(lower),u=np.array(upper),
      verbose=False,eps_abs=1e-7,eps_rel=1e-7,max_iter=25000,polishing=True,adaptive_rho=True)
    sol=solver.solve()
    lb=np.array(lower);ub=np.array(upper)
    y=sol.x
    if y is None or not np.all(np.isfinite(y)) or np.max(abs(y))>1e4:
        y=np.zeros(nv);y[[em,hm,sp,sl]]=[pk,peakH,spread,max(0.,gm-limit)]
        y[lo:hi]=harray.min(0);y[hi:ab]=harray.max(0)
    def violation(y):
        ay=A@y
        return float(max((lb-ay).max(),(ay-ub).max(),0.))
    raw=y.copy();initial_v=violation(y);okup=np.isfinite(ub);oklo=np.isfinite(lb)
    U=vstack((A[okup],-A[oklo]),format='csc');right=np.r_[ub[okup],-lb[oklo]]
    scale=np.ones(nv);scale[[em,hm,sp,sl,diam]]=[.12,.12,.12,.001,.01]
    repair='already feasible';gap=0.
    if initial_v>2e-8:
        I=eye(nv,format='csc');col=csc_matrix(-scale[:,None]);marg=csc_matrix((len(right),1))
        C=vstack((hstack((U,marg)),hstack((I,col)),hstack((-I,col))),format='csc')
        objective=np.r_[np.zeros(nv),1.]
        aopt={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9}
        lp=linprog(objective,A_ub=C,b_ub=np.r_[right,y,-y],bounds=[(None,None)]*nv+[(0,None)],method='highs',options=aopt)
        repair=lp.message
        if lp.success:y=lp.x[:-1];gap=float(lp.x[-1])
    v=violation(y);X=np.einsum('nik,nk->ni',D,y[:nd].reshape(n,rh))
    info=dict(status=sol.info.status,iterations=sol.info.iter,initial_violation=initial_v,repair=repair,repair_distance=gap,
        violation=v,rows=A.shape[0],variables=nv,modeled_spectrum=y[em],modeled_period=y[hm],modeled_spread=y[sp],
        modeled_endpoint=float(np.max(abs(fend+E@y[:nd]))),geometry_slack=y[sl],trust=trust,weighted_initial_energy=float(weighted0),maximum_step=float(abs(X).max()),
        modulus_singular_range=np.array([np.min(np.array(singular),axis=0),np.max(np.array(singular),axis=0)]).tolist(),
        feasible=v<2e-7)
    return X,info,dict(raw_reduced_solution=raw,repaired_reduced_solution=y,local_direction_basis=D)
