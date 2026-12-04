"""Optimize a physical twist, a positive smoothing bank and a wider receiving path using both true contact directions."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.distance import cdist
import r938_smooth_and_turn_complete_wide_spatial_latitudes_while_preserving_the_two_registered_hard_boundaries as shape
rings=shape.rings

def paths(X,radius,derivative=None):
    rows=np.unique(np.rint(np.linspace(0,len(X)-1,9)).astype(int));angles=X.shape[1];bucket=8
    # Every start partition is allowed to reach the entire receiving rim.
    starts=np.array_split(np.arange(angles),bucket);cost=np.full((bucket,angles),np.inf)
    for i,a in enumerate(starts):cost[i,a]=0.
    previous=[]
    for i,j in zip(rows,rows[1:]):
        dd=cdist(X[i],X[j]);v=dd/(2*radius)
        edge=np.where(v<1.,2*radius*np.arcsin(np.minimum(v,1.)),np.inf)
        val=cost[:,:,None]+edge;pred=val.argmin(axis=1)
        cost=val[np.arange(bucket)[:,None],pred,np.arange(angles)[None,:]];previous.append(pred)
    ds=[];jj=[]
    for i in range(bucket):
        t=int(np.argmin(cost[i]));dist=cost[i,t]
        if not np.isfinite(dist):continue
        ids=[t]
        for pred in previous[::-1]:t=pred[i,t];ids.append(int(t))
        ids=ids[::-1];ds.append(dist)
        if derivative is not None:
            sep=np.diff(X[rows,ids],axis=0);lens=np.linalg.norm(sep,axis=1)
            delta=np.diff(derivative[rows*angles+ids],axis=0)
            unit=sep/np.maximum(lens[:,None]*np.sqrt(np.maximum(1-(lens/(2*radius))**2,1e-16))[:,None],1e-12)
            jj.append(np.einsum('ic,imc->m',unit,delta))
    if not ds:raise ArithmeticError('All actual chord chains leave the local rolling-ball interval')
    return np.array(ds),np.array(jj)

spec={'m':(1.5,0.,True),'p':(1.3,0.,True),'a':(.95,0.,True),'curv':(1.,1.,True),
        'contact':(3.5,0.,False),'radius':(15.,0.,False),'path':(9.,0.,False)}

class Fit:
    def __init__(self,world,profile,ds,hard,B):
        self.model=world;self.y=world.y;self.u=world.u;self.P=profile;self.c=ds/profile
        self.hard=hard;self.B=B;self.slot=world.P.cap[1]/5
    def values(self,x,jac=False):
        world=self.model
        if jac:W,D=world.field(x,True)
        else:W=world.field(x);D=None
        h=rings.Layout.__new__(rings.Layout)
        h.y=self.y;h.u=self.u;h.P=np.repeat(self.P,len(self.u));h.c=np.repeat(self.c,len(self.u))
        h.base=W.reshape(6,-1,3);h.D=D;h.hard=self.hard;h.B=self.B;h.size=world.n
        h.field=lambda _:h.base
        raw=h.measure(None,jac);m,p,A=shape.phase_values(W,self.u);chain,jj=paths(W[0],self.slot,None if D is None else D[0])
        vals=dict(curv=raw[0]['curv'],contact=raw[0]['contact'],radius=raw[0]['radius'],m=np.log(m).ravel(),
                  p=np.log(p/self.P),a=(A/self.P[:,None]).ravel(),path=1-chain/world.L)
        if not jac:return vals
        nr,nu=m.shape;size=world.n;v=np.linalg.norm(W[2],axis=2);e=W[2]/v[:,:,None]
        ell,harm,acc=W[1],W[2],W[4]
        dT,dU,dM=(D[i].reshape(nr,nu,size,3) for i in (1,2,4))
        dv=np.sum(e[:,:,None]*dU,axis=-1);de=(dU-e[:,:,None]*dv[:,:,:,None])/v[:,:,None,None]
        a=np.sum(ell*e,axis=-1)
        dpr=np.sum((ell-a[:,:,None]*e)[:,:,None]*(dT-a[:,:,None,None]*de),axis=-1)/m[:,:,None]**2
        def dot(a,b):return np.sum(a*b,axis=-1)
        da=dot(dT,e[:,:,None])+dot(ell[:,:,None],de)
        vs=dot(e,acc);dvs=dot(de,acc[:,:,None])+dot(e[:,:,None],dM)
        def prim(a):
            z=(a[:,:-1]+a[:,1:])*np.pi/nu
            return np.concatenate((np.zeros_like(a[:,:1]),np.cumsum(z,axis=1)),axis=1)
        dp=dv.mean(axis=1);ps=vs.mean(axis=1);dps=dvs.mean(axis=1)
        dA=da-prim(dvs)+prim(dv)*(ps/p)[:,None,None]+prim(v)[:,:,None]*(dps/p[:,None]-dp*(ps/p**2)[:,None])[:,None]
        J=dict(curv=raw[2]['curv'],contact=raw[2]['contact'],radius=raw[2]['radius'],m=dpr.reshape(-1,size),
               p=dp/p[:,None],a=(dA/self.P[:,None,None]).reshape(-1,size),path=-jj/world.L)
        return vals,J,D
    def grade(self,v):
        summary={}
        for k,(w,b,symmetric) in spec.items():
            a=abs(v[k]) if symmetric else v[k]
            summary[k]=float(max(0.,a.max()-b))
        weights=np.array([w[0]*summary[k] for k,w in spec.items()])
        return .56*weights.max()+.44*weights.sum(),summary
    def step(self,x,rowcap):
        vals,J,D=self.values(x,True);w=self.model;n=w.n;g=len(spec);A=[];b=[]
        for j,(k,(weight,level,sym)) in enumerate(spec.items()):
            for sign in ((-1,1) if sym else (1,)):
                val=sign*vals[k]-level;ix=np.argsort(val)[-rowcap:];mat=np.zeros((len(ix),n+g+1))
                mat[:,:n]=sign*J[k][ix];mat[:,n+j]=-1.;A.append(mat);b.append(-val[ix])
            line=np.zeros((1,n+g+1));line[0,n+j]=weight;line[0,-1]=-1;A.append(line);b.append([0.])
        bounds=[];coef=x.reshape(w.nr,w.O)
        for i,row in enumerate(coef):
            simple=np.zeros((1,n+g+1));simple[0,i*w.O:i*w.O+w.ns]=1;A.append(simple);b.append([1-row[:w.ns].sum()])
            for j,a in enumerate(row):
                lo,hi,step=(0.,1.,.50) if j<w.ns else ((-1.2,1.2,.30) if j==w.O-1 else (-.53,.53,.12))
                bounds.append([max(-step,lo-a),min(step,hi-a)])
        bounds+= [[0,None]]*(g+1);obj=np.r_[np.zeros(n),[.44*q[0] for q in spec.values()],.56]
        P=np.repeat(self.P,len(self.u))[:,None,None];c=np.repeat(self.c,len(self.u))[:,None,None]
        trusts=(D[0],D[1],D[2]/P,D[3],(D[4]-c*D[2])/P,D[5]/P**2+c*D[1])
        lim=[.09,.38,.38,2.4,2.4,2.4];seen=set()
        for it in range(5):
            sol=linprog(obj,A_ub=np.vstack(A),b_ub=np.concatenate(b),bounds=bounds,method='highs')
            if not sol.success:raise ArithmeticError(sol.message)
            dx=sol.x[:n];added=0
            for j,(d,M) in enumerate(zip(trusts,lim)):
                q=np.einsum('nmc,m->nc',d,dx)*np.sqrt(3)/M
                for ix in np.argsort(abs(q).ravel())[-18:]:
                    sign=np.sign(q.ravel()[ix]);key=(j,ix,sign)
                    if abs(q.ravel()[ix])>1+1e-8 and key not in seen:
                        seen.add(key);added+=1;A.append(np.r_[sign*d[ix//3,:,ix%3],np.zeros(g+1)][None]);b.append([M/np.sqrt(3)])
            if not added:break
        ratio=max(np.max(abs(np.einsum('nmc,m->nc',d,dx)))*np.sqrt(3)/M for d,M in zip(trusts,lim))
        return dx/max(1.,ratio),dict(exchanges=it+1,trust_scale=float(1/max(1.,ratio)),predicted=float(sol.fun))
