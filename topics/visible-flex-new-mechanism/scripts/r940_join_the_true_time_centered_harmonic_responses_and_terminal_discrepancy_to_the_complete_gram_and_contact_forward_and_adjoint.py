"""Joint true tensor and harmonic least squares with time-mean, endpoint and active geometry rows."""
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from full_spline_active_program import temporal_support
from joint_world_and_material_rows import DIM

def augmented(stations,rows,motions,ts,nodes,vref,power=1.,wperiod=1.25,wshape=.50):
    times=np.array([s.t for s in stations]);nt=len(times);n=len(nodes);nn=stations[0].n
    if times[0]!=0 or times[-1]!=1 or np.any(np.diff(times)<=0):raise ArithmeticError('closed time grid')
    wt=np.diff(np.r_[0.,.5*(times[1:]+times[:-1]),1.]);m=len(vref)
    T=np.zeros((nt,n))
    for i,t in enumerate(times):
        for j,a in temporal_support(ts,t,nodes).items():T[i,j]=a
    amp=np.stack([np.linalg.norm(s.res,axis=1) for s in stations])
    W=np.sqrt(wt[:,None]*stations[0].mass[None]*(.25+amp/max(amp.max(),1e-12))**power)
    W/=np.linalg.norm(W)
    H=np.stack([vals[3] for _,vals,_ in rows]);JH=np.stack([jac[3] for _,_,jac in rows])
    hs=np.sqrt(wt/m)*wperiod
    # Active physical geometry rows include the initial diameter contribution.
    frame=[x[1][1] for x in rows]
    M=min(18,min(len(k) for k in frame));d=np.stack([k[:M] for k in frame])
    Jd=np.stack([x[2][1][:M] for x in rows])
    db=rows[0][1][2];imax=int(np.argmax(db));dD=rows[0][2][2][imax]/db[imax]
    dw=wshape*np.sqrt(wt[:,None]/M)*np.maximum(0.,np.minimum(1.,(d-.97)/.025))
    dr=np.maximum(0.,d-.9935)
    wm=.65*np.clip([(limit+.025-mag)/.025 for mag,_,_,limit in motions],0,1)
    scales=[.10/np.sqrt(n),.035/np.sqrt(n)]
    smooth=scales[1]/np.sqrt(np.maximum(np.diff(nodes),1e-5)*n)
    shape=[(nt,nn,3),(nt,m),(nt,m),(m,),(nt,M),(len(motions),),(n,DIM),(n-1,DIM)]
    cuts=np.cumsum([0]+[int(np.prod(z)) for z in shape]);N=int(cuts[-1])
    def measure(j,direction):return np.einsum('tki,ti->tk',j,direction,optimize=True)
    def load(j,v):return np.einsum('tki,tk->ti',j,v,optimize=True)
    def scalars(h):return hs[:,None]*h,.8*hs[:,None]*(h-wt@h),1.4*wperiod*(h[-1]-h[0])/np.sqrt(m)
    def act(z):
        X=z.reshape(n,DIM);Y=T@X;h=measure(JH,Y);v=measure(Jd,Y)+d*(dD@Y[0])
        tensor=np.stack([st.act(y) for st,y in zip(stations,Y)])*W[:,:,None]
        mark=np.array([a@Y[0]+b@Y[-1]-limit*(dD@Y[0]) for _,a,b,limit in motions])
        return np.concatenate([y.ravel() for y in (tensor,*scalars(h),dw*v,wm*mark,scales[0]*X,smooth[:,None]*np.diff(X,axis=0))])
    def adj(z):
        a,b,c,e,f,j,rg,sm=[z[cuts[i]:cuts[i+1]].reshape(h) for i,h in enumerate(shape)]
        q=.8*hs[:,None]*c;h=hs[:,None]*b+q-wt[:,None]*q.sum(axis=0)
        v=1.4*wperiod*e/np.sqrt(m);h[-1]+=v;h[0]-=v
        yf=dw*f;Y=load(JH,h)+load(Jd,yf)
        Y[0]+=dD*np.sum(d*yf)
        for y,(_,a,b,limit) in zip(wm*j,motions):Y[0]+=y*(a-limit*dD);Y[-1]+=y*b
        for i,st in enumerate(stations):Y[i]+=st.adj(a[i]*W[i,:,None])
        X=T.T@Y+scales[0]*rg;q=smooth[:,None]*sm;X[1:]+=q;X[:-1]-=q
        return X.ravel()
    # Only deficits press the marked motions, whose full values are recomputed on actual trial endpoints.
    marks=np.array([min(0.,mag-limit-.001) for mag,_,_,limit in motions])
    a,b,c=scalars(H-vref[None])
    residual=np.concatenate([y.ravel() for y in (np.stack([s.res for s in stations])*W[:,:,None],a,b,c,dw*dr,wm*marks,np.zeros(shape[-2]),np.zeros(shape[-1]))])
    A=LinearOperator((N,n*DIM),matvec=act,rmatvec=adj,dtype=float);rng=np.random.default_rng(7169)
    u=rng.normal(size=n*DIM);w=rng.normal(size=N);l=(A@u)@w;r=u@A.rmatvec(w);err=abs(l-r)/(1+abs(l)+abs(r))
    if err>2e-10:raise ArithmeticError(('coupled period-tensor-geometry adjoint',err))
    sol=lsmr(A,-residual,atol=7e-7,btol=7e-7,maxiter=105);value=residual+A@sol[0]
    energy=lambda z:[float(z[cuts[i]:cuts[i+1]]@z[cuts[i]:cuts[i+1]]) for i in range(len(shape))]
    return sol[0].reshape(n,DIM),dict(adjoint=err,rows=N,variables=n*DIM,initial=energy(residual),modeled=energy(value),stop=int(sol[1]),iterations=int(sol[2]),normal_residual=float(sol[4]))
