"""Reduce a genuine full three-Gram Gauss-Newton model subject to the actual normal-ball, period and motion differentials."""
import numpy as np
import osqp
from scipy.sparse import csc_matrix,coo_matrix,triu
from full_spline_active_program import temporal_support
from joint_world_and_material_rows import DIM

def correction(rows,motion,stations,ts,nodes,vref,directions,trust):
    n=len(nodes);rh=6;D=np.zeros((n,DIM,rh))
    D[:,:,0]=directions[0];D[:,:,1]=directions[1]
    pk=max(v[0].max() for _,v,_ in rows)
    for sup,(e,g,d,h),(de,dg,dd,dh) in rows:
        a=(h-vref);i=np.argmax(abs(a));raw=[-np.sign(a[i])*dh[i]]
        hot=np.flatnonzero(g>=max(.988,g.max()-.009))
        raw.append(-np.sum((.05+np.maximum(0,g[hot]-.985)[:,None])*dg[hot]/np.maximum(1e-12,np.linalg.norm(dg[hot],axis=1))[:,None],axis=0) if len(hot) else np.zeros(DIM))
        ind=np.flatnonzero(e>=max(.65*pk,e.max()-.05));raw.append(-np.mean(de[ind],axis=0) if len(ind) else np.zeros(DIM))
        for k,w in sup.items():
            for j,x in enumerate(raw):D[k,:,2+j]+=w*x/max(1e-10,np.linalg.norm(x))
    for x,a,b,lim in motion:
        if x<lim+.04:
            D[0,:,5]+=a/max(1e-10,np.linalg.norm(a))
            D[-1,:,5]+=b/max(1e-10,np.linalg.norm(b))
    for k in range(n):
        for j in range(rh):D[k,:,j]*=trust/max(1e-12,np.max(abs(D[k,:,j])))
    m=len(vref);nd=n*rh;em=nd;hm=em+1;sp=hm+1;sl=sp+1;diam=sl+1;lo=diam+1;hi=lo+m;nv=hi+m
    P=np.eye(nv)*1e-10;c=np.zeros(nv);c[[em,hm,sp,sl]]=[.30,.48,.15,85.]
    rr=[];cc=[];vv=[];lower=[];upper=[]
    def row(cols,vals,l,u):
        j=len(upper);nz=np.flatnonzero(vals)
        rr.extend([j]*len(nz));cc.extend(np.asarray(cols)[nz]);vv.extend(np.asarray(vals)[nz])
        lower.append(l);upper.append(u)
    def le(ix,x,tail,z):
        row(np.r_[ix,[j for j,_ in tail]].astype(int),np.r_[x,[a for _,a in tail]],-np.inf,z)
    qmass=1/np.linalg.det(stations[0].L);qmass/=qmass.sum()
    times=np.array([st.t for st in stations]);wt=np.diff(np.r_[0.,.5*(times[1:]+times[:-1]),1.])
    gm=max(q[1].max() for _,q,_ in rows);limit=min(.99925,max(.99835,gm-.00043))
    db=rows[0][1][2].max()
    peakH=max(np.max(abs(q[3]-vref)) for _,q,_ in rows)
    harray=np.stack([q[3] for _,q,_ in rows]);spread=np.ptp(harray,axis=0).max()
    weighted0=0
    for i,((sup,(e,g,d,h),loads),st) in enumerate(zip(rows,stations)):
        idx=np.array([k*rh+j for k in sup for j in range(rh)])
        cols=np.column_stack([w*D[k,:,j] for k,w in sup.items() for j in range(rh)])
        # This is the actual weighted full least-squares objective in the joined directions.
        res=st.res.ravel();w=np.repeat(qmass*(1+3*(np.linalg.norm(st.res,axis=1)/max(.01,pk))**4),3)*wt[i]
        J=np.column_stack([st.act(v).ravel() for v in cols.T])
        P[np.ix_(idx,idx)]+=2*(J.T*w)@J
        c[idx]+=2*J.T@(w*res);weighted0+=w@(res*res)
        a,b,z,f=[G@cols for G in loads]
        for val,u in zip(e,a):le(idx,u,[(em,-1.)],-val)
        for val,u in zip(g,b):le(idx,u,[(diam,val),(sl,-1.)],limit-val)
        if i==0:
            for val,u in zip(d,z):le(idx,u/db,[(diam,-1.)],1-val/db)
        for j,(val,u) in enumerate(zip(h,f)):
            le(idx,u,[(hm,-1.)],vref[j]-val);le(idx,-u,[(hm,-1.)],val-vref[j])
            le(idx,u,[(hi+j,-1.)],-val);le(idx,-u,[(lo+j,1.)],val)
    for j in range(m):le([],[],[(hi+j,1.),(lo+j,-1.),(sp,-1.)],0.)
    for mag,a,b,lim in motion:
        idx=np.r_[np.arange(rh),nd-rh+np.arange(rh)]
        le(idx,np.r_[-a@D[0],-b@D[-1]],[(diam,lim)],mag-lim)
    for k in range(n):
        idx=k*rh+np.arange(rh);row(idx,np.ones(rh),0,1)
        for j in idx:row([j],[1.],0,1)
    for j,l,u in [(em,0,pk+1e-8),(hm,0,peakH+1e-8),(sp,0,spread+1e-8),(sl,0,max(0,gm-limit)+1e-6),(diam,-.01,.01)]:
        row([j],[1.],l,u)
    A=coo_matrix((vv,(rr,cc)),shape=(len(upper),nv)).tocsc()
    solver=osqp.OSQP();solver.setup(P=triu(csc_matrix(P),format='csc'),q=c,A=A,l=np.array(lower),u=np.array(upper),
      verbose=False,eps_abs=1e-7,eps_rel=1e-7,max_iter=25000,polishing=True,adaptive_rho=True)
    sol=solver.solve()
    if sol.x is None or not np.all(np.isfinite(sol.x)):return np.zeros((n,DIM)),dict(status=sol.info.status,feasible=False)
    y=sol.x;ay=A@y;v=max(float(np.max(np.array(lower)-ay)),float(np.max(ay-np.array(upper))))
    X=np.einsum('nik,nk->ni',D,y[:nd].reshape(n,rh))
    info=dict(status=sol.info.status,iterations=sol.info.iter,violation=v,rows=A.shape[0],variables=nv,
        modeled_spectrum=y[em],modeled_period=y[hm],modeled_spread=y[sp],geometry_slack=y[sl],
        trust=trust,weighted_initial_energy=float(weighted0),maximum_step=float(abs(X).max()),feasible=v<1e-5)
    return (X if v<1e-5 else np.zeros_like(X)),info
