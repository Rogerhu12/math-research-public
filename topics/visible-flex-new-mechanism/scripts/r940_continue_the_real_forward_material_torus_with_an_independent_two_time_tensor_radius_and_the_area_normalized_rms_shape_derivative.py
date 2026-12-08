"""Continue the retained forward-coordinate world using independent paired times and the complete smooth mean-square metric load."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import csr_matrix,vstack,hstack,eye
from scipy.optimize import linprog
import forward_world as w
from forward_world import P,size,N,nt,tr,lengths,packed

class Loads:
    def __init__(self,st,C,h):
        c=np.einsum('k,knd->nd',st.time,C)
        W=st.base+st.b.jets(c);self.st=st
        self.T=T=W[:,1:3];base=T@tr(T);iv=np.linalg.inv(base)
        a=lengths(np.cross(T[:,0],T[:,1]));self.s2=st.base_area/a.mean()
        self.G=self.s2*base
        cot=np.einsum('p,pij,pjd->pid',a/a.sum(),iv,T,optimize=True)
        self.area=(st.b.b[1].T@cot[:,0]+st.b.b[2].T@cot[:,1]).ravel()
        self.M=st.L@(np.eye(2)+packed(st.b.b[0]@h))@tr(st.L)
    def full(self,physical,common=None):
        return np.r_[np.outer(self.st.time,physical).ravel(),np.zeros(3*N) if common is None else common]
    def logrow(self,i,d):
        t=d@self.T[i];raw=w.physrow(self.st.b,i,[(1,d[0]*t),(2,d[1]*t)])
        return self.full(2*raw/np.dot(t,t)-self.area)
    def mean_row(self):
        Z=np.linalg.inv(self.M);G=self.G;A=Z@G@Z-Z;B=Z@G@Z-Z@G@Z@G@Z
        total=np.mean(np.einsum('pij,pij->p',A,G))
        L=2*self.s2*(A@self.T)/len(A)
        phys=(self.st.b.b[1].T@L[:,0]+self.st.b.b[2].T@L[:,1]).ravel()-total*self.area
        T=tr(self.st.L)@B@self.st.L;field=np.stack([T[:,0,0],2*T[:,0,1],T[:,1,1]],axis=1)
        return self.full(phys,(self.st.b.b[0].T@field/len(A)).ravel())

def pairs(dataset,loads):
    G=np.stack([s.G for s in dataset]);n=G.shape[1]
    prices=np.zeros(n);which=np.zeros((n,3),int);ii=np.arange(n)
    for i in range(len(G)):
        for j in range(i):
            Q=np.linalg.inv(np.linalg.cholesky(G[j]));e=np.linalg.eigvalsh(Q@G[i]@tr(Q))
            k=np.argmax(abs(np.log(e)),axis=1);v=.5*abs(np.log(e[ii,k]))
            mask=v>prices;prices[mask]=v[mask];which[mask]=np.column_stack((np.full(n,i),np.full(n,j),k))[mask]
    if not loads:return float(prices.max())
    raw=[]
    for p in np.argsort(prices)[-118:]:
        i,j,k=which[p];Q=np.linalg.inv(np.linalg.cholesky(G[j,p]))
        a,uv=np.linalg.eigh(Q@G[i,p]@Q.T);d=Q.T@uv[:,k];sg=np.sign(np.log(a[k]))
        raw.append(.5*sg*(dataset[i].logrow(p,d)-dataset[j].logrow(p,d)))
    return prices.max(),csr_matrix(np.stack(raw)),np.sort(prices)[-118:]

def move(sts,C,h,trust):
    data=[Loads(st,C,h) for st in sts];pair,R,pr=pairs(data,True)
    mats=[];limits=[];mx=0.
    for st in sts:
        y,A,v,k=st.state(C,h,True);mx=max(mx,y['metric'])
        if st.t==0:
            only=k=='g';A=A[only];v=v[only];k=k[only]
        k=k=='g';limit=min(.99974,max(.9989,max(y['focal'],y['ball'])+.000012))
        mats.append(hstack([A,csr_matrix((-k.astype(float))[:,None])],format='csr'));limits.extend(np.where(k,-v,limit-v))
    fac=mx/pair
    mats.append(hstack([fac*R,csr_matrix(-np.ones((len(pr),1)))],format='csr'));limits.extend(-fac*pr)
    # A separate smooth energy inequality guards the whole tensor distribution.
    mean=np.mean([z.mean_row() for z in data],axis=0)
    mats.append(csr_matrix(np.r_[mean,0.][None]));limits.append(-min(2e-5,trust*.015))
    A=vstack(mats,format='csr');I=eye(size,format='csr');zz=csr_matrix((size,1))
    AA=vstack([hstack([A,csr_matrix((A.shape[0],size))]),hstack([I,zz,-I]),hstack([-I,zz,-I])],format='csr')
    d=[(0.,0.)]*(3*N)+[(-trust,trust)]*(P-3*N)+[(-6*trust,6*trust)]*(3*N)+[(0,2.)]+[(0,None)]*size
    sol=linprog(np.r_[np.zeros(size),1,np.full(size,.000010)],A_ub=AA,b_ub=np.r_[limits,np.zeros(2*size)],bounds=d,method='highs')
    if not sol.success:return None,pair,str(sol.message)
    return (sol.x[:P].reshape(C.shape),sol.x[P:size].reshape(h.shape)),pair,[sol.nit,sol.x[size],A.shape[0]]

def audit(f,S,C,h,ts,needpair):
    rows=[];G=[]
    for t in ts:
        st=w.Station(f,t,S);v=st.state(C,h);rows.append([t,v['metric'],v['rms'],v['low'],v['high'],v['focal'],v['ball'],v['scale']])
        if t==0:first=v['X']
        if t==1:sig=[w.signed_witness(first,v['X'],s)['lower']/2.66478 for s in (1,-1)]
        if needpair:G.append(type('state',(),{'G':v['G']})())
    a=np.array(rows);return dict(metric=a[:,1].max(),rms=np.sqrt(np.mean(a[:,2]**2)),focal=a[:,5].max(),ball=a[:,6].max(),
               macro=sig,half_pair=pairs(G,False) if needpair else None)

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    old=np.load(p/'full-forward-chart-world-and-common-physical-field.npz');C=old['world'];h=old['tensor']
    if not np.any(C):raise ValueError('physical seed was expected to have a nonzero world displacement')
    F=w.Family(p);grid=w.Grid(45,55,.232);time=np.linspace(0.,1.,21)
    sts=[w.Station(F,t,grid) for t in time];state=w.summary(sts,C,h);initial=state.copy()
    oldC=C.copy();oldh=h.copy();trust=.0036;accepted=[];paths=[]
    for j in range(8):
        d,prev,meta=move(sts,C,h,trust);trials=[]
        if d is not None:
            dc,dh=d;okay=False
            for alpha in (.5,.25,.125,.0625,.03125,.015625):
                q,k=C+alpha*dc,h+alpha*dh;v=w.summary(sts,q,k)
                pair=pairs([Loads(st,q,k) for st in sts],False)
                okay=(v['metric']<state['metric']-2e-6 and v['rms']<state['rms']-1e-6 and pair<prev-1e-6 and
                    v['focal']<.9999 and v['ball']<.99995 and min(v['macro'])>.302 and np.linalg.eigvalsh(np.eye(2)+packed(k)).min()>.60)
                trials.append([alpha,pair,v,bool(okay)])
                if okay:
                    C,h,state=q,k,v;accepted.append([j,alpha,pair,v]);print('accepted full mean-and-pair physical torus',j,alpha,pair,v,flush=True);break
            if not okay:trust*=.62
        else:trust*=.62
        paths.append([meta,trials])
        np.savez_compressed(o/'paired-full-forward-chart-world-and-common-physical-field.npz',world=C,tensor=h)
        (o/'working-forward-quadratic-radius-history.json').write_text(json.dumps([initial,accepted,paths],default=lambda v:v.item()))
    fine=w.Grid(83,89,.312);ts=np.linspace(0,1,65)
    print('independent retained first shape',audit(F,fine,oldC,oldh,ts,False),flush=True)
    fine_new=w.Grid(85,93,.341);new=audit(F,fine_new,C,h,ts,False)
    pairgrid=w.Grid(43,51,.314)
    met=audit(F,pairgrid,C,h,ts,True)
    print('independent paired full-world and common-tensor update',new,met,'steps',len(accepted),flush=True)
    (o/'independent-forward-pair-and-tensor.json').write_text(json.dumps([new,met],default=lambda v:v.item()))
if __name__=='__main__':main()
