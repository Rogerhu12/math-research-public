"""Finite Schur cuts for two genuinely moving tangent planes and all five real spatial bodies."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree

def subset(f,ids):
    return {k:v[ids] for k,v in f.items()}

def spectrum(G,M):
    l=np.linalg.inv(np.linalg.cholesky(G))
    lam,V=np.linalg.eigh(l@M@l.transpose(0,2,1))
    return lam,l.transpose(0,2,1)@V

def inherited(world,maps,x,u):
    P=np.broadcast_to(np.eye(2),(len(x),2,2)).copy()
    for m in reversed(maps):
        x,u,J=m.read(x,u);P=P@J
    v=u+world.tau*np.pi/2
    basis=world.labels.values(x,v);i,j=world.ns,world.nl
    Q=np.empty_like(P)
    for k,row in enumerate((basis[1],basis[3])):
        Q[:,k,0]=(k==0)+row@world.c[i:i+j];Q[:,k,1]=(k==1)+row@world.c[i+j:]
    F=world.read(x,u)
    return dict(X=F['X'],N=F['N'],T=F['T'],II=F['II'],material_C=P@Q@F['J'])

def select(values,count):
    n=min(len(values),count)
    if not n:return np.array([],int)
    return np.argpartition(values,len(values)-n)[-n:]

class Master:
    def __init__(self,body,frames,hard,opt):
        self.body=body;self.frames=frames;self.hard=hard;self.opt=opt;self.n=body[0].n;self.nz=5*self.n
        self.cols=self.nz+13;self.A=[];self.B=[]
        self.base=[b.read(f) for b,f in zip(body,frames)]
        self.G=self.base[0]['g'];self.limits=[]
        for F in self.base[1:]:
            vals,_=spectrum(self.G,F['g'])
            a=max(1.0001,vals.max()**opt['fraction'])
            b=max(1.0001,(1/vals.min())**opt['fraction'])
            self.limits.append((a,b))
        self.base_poses=[b.c.copy() for b in body]
    def rows(self,J,r,group,ids):
        r=np.asarray(r);a=np.zeros((len(r),self.cols))
        for i,j in zip(ids,J):a[:,i*self.n:(i+1)*self.n]+=j
        if group>=0:a[:,self.nz+group]=-1
        self.A.extend(a);self.B.extend(-r)
    def scalar_shape_constraints(self,i):
        b=self.body[i];n=b.n;C=b.c.reshape(-1,5)
        A=np.eye(n).reshape(-1,5,n)
        for col in (0,1):
            for sg in (-1,1):
                M=-A[:,col]+sg*A[:,2];self.rows([M],M@b.c-.40,-1,[i])
        pad=np.pad(A[:,4],((3,3),(0,0)))
        D=5*np.diff(pad,axis=0)/((b.hi-b.lo)*(b.t[6:-1]-b.t[1:-6]))[:,None]
        for sg in (-1,1):self.rows([sg*D],sg*(D@b.c)-.48,-1,[i])
    def metric(self,delta):
        Fbase=self.base;checked=[b.read(f,b.c+d) for b,f,d in zip(self.body,self.frames,delta)]
        out=[]
        for k,(M,H) in enumerate(self.limits,start=1):
            sides=[]
            for side,(left,right,ratio,scale) in enumerate(((k,0,M,M),(0,k,H,1.))):
                La=Fbase[right]['U'];Lb=checked[right]['U']
                Llin=Lb@La.transpose(0,2,1)+La@Lb.transpose(0,2,1)-Fbase[right]['g']
                E,V=spectrum(self.G,(checked[left]['g']-ratio*Llin)/scale)
                err=E[:,1];ids=select(err,self.opt['metric_cuts'])
                v=V[ids,:,1]
                F=self.body[left].read(subset(self.frames[left],ids),derivative=True)
                G=self.body[right].read(subset(self.frames[right],ids),derivative=True)
                # The candidate left tangent supplies a support plane, while the lower side
                # is always linearized at the current physical base, for every exchange pass.
                def mv(x):return np.einsum('ni,nib->nb',v,x)
                def diff(u,du):return 2*np.einsum('nb,ni,nibd->nd',u,v,du)
                a=mv(checked[left]['U'][ids]);u=mv(F['U']);w=mv(G['U'])
                r=(2*np.sum(a*u,axis=1)-np.sum(a*a,axis=1)-ratio*np.sum(w*w,axis=1))/scale
                self.rows([diff(a,F['dU'])/scale,-ratio*diff(w,G['dU'])/scale],r,2*(k-1)+side,[left,right])
                sides.append(float(err.max()))
            out.append(sides)
        return out
    def geometry(self,i):
        f=self.base[i];base=self.frames[i];obj=self.body[i];r=.36;group=8+i;X=f['X'];N=f['N']
        def at(ids):return obj.read(subset(base,ids),derivative=True)
        for j in range(2):
            y=r*abs(f['K'][:,j])-1;ids=select(y,self.opt['bend_cuts']);g=at(ids)
            self.rows([r*np.sign(g['K'][:,j,None])*g['dk'][:,j]],y[ids],group,[i])
        norm=np.linalg.norm(X,axis=1);ids=select(norm,12);g=at(ids)
        self.rows([6*np.einsum('ni,nid->nd',X[ids]/norm[ids,None],g['dX'])],6*(norm[ids]-1.797),group,[i])
        h=f['horizontal_support'];ids=select(-h,12);g=at(ids);nh=N[ids,:2]
        l=np.linalg.norm(nh,axis=1);a=nh/l[:,None];q=(X[ids,:2]-h[ids,None]*a)/l[:,None]
        dh=np.einsum('ni,nid->nd',a,g['dX'][:,:2])+np.einsum('ni,nid->nd',q,g['dN'][:,:2])
        self.rows([-8*dh],8*(.365-h[ids]),group,[i])
        if i==0:
            ids=select(abs(X[:,1]),18);g=at(ids)
            self.rows([8*np.sign(X[ids,1,None])*g['dX'][:,1]],8*(abs(X[ids,1])-.557),group,[i])
        hx,hn=self.hard[i];v=np.r_[X,hx];n=np.r_[N,hn];nh=len(v);nfree=len(X);R=np.array([1,1,-1.])
        v=np.r_[v,v*R];n=np.r_[n,n*R];tree=cKDTree(v)
        def columns(idx):
            ii=idx%nh;live=ii<nfree;dx=np.zeros((len(idx),3,self.n));dn=np.zeros_like(dx)
            if np.any(live):
                g=at(ii[live]);dx[live]=g['dX'];dn[live]=g['dN']
            dx[idx>=nh]*=R[None,:,None];dn[idx>=nh]*=R[None,:,None]
            return dx,dn
        for sg in (-1,1):
            ce=v+sg*r*n;d,ind=tree.query(ce,k=9)
            d[np.linalg.norm(v[ind]-v[:,None,:],axis=2)<.035]=np.inf
            ids=np.arange(len(v));j=d.argmin(axis=1);target=ind[ids,j];dist=d[ids,j]
            good=ids[np.isfinite(dist)&((ids%nh<nfree)|(target%nh<nfree))]
            ids=good[select(-dist[good],self.opt['ball_cuts'])];target=target[ids]
            dx,dn=columns(ids);dy,_=columns(target)
            ray=(ce[ids]-v[target])/np.maximum(1e-13,dist[ids,None])
            self.rows([-9*np.einsum('ni,nid->nd',ray,dx+sg*r*dn-dy)],9*(r-dist[ids]),group,[i])
    def solve(self):
        for i in range(5):self.geometry(i);self.scalar_shape_constraints(i)
        delta=np.zeros((5,self.n));history=[];cost=np.r_[np.zeros(self.nz),np.ones(8),np.full(5,self.opt['shape_weight'])]
        lim=np.tile(self.opt['trust'],self.n//5);abs_lim=np.tile(self.opt['absolute_bounds'],self.n//5)
        bounds=[]
        for b in self.body:bounds.extend(zip(np.maximum(-lim,-abs_lim-b.c),np.minimum(lim,abs_lim-b.c)))
        bounds.extend([(0,None)]*13);pred=None;last=None
        for j in range(self.opt['exchange_passes']+1):
            gap=self.metric(delta)
            actual=np.asarray(gap).ravel()
            h=dict(pass_index=j,upper_and_inverse_lower_maxima=gap,rows=len(self.B))
            if pred is not None:h['excess_above_previous_work_slacks']=float(np.max(actual-pred))
            history.append(h)
            if j>=self.opt['exchange_passes'] or (pred is not None and np.max(actual-pred)<2e-5):break
            result=linprog(cost,A_ub=np.asarray(self.A),b_ub=np.asarray(self.B),bounds=bounds,method='highs')
            if not result.success:
                h['solver']=result.message;break
            delta=result.x[:self.nz].reshape(5,-1);pred=result.x[self.nz:self.nz+8];last=result.x[self.nz:].tolist()
            h['new_objective']=float(result.fun)
        return delta,dict(limits=self.limits,history=history,working_slacks=last)
