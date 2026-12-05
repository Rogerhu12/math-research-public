"""Directly vary a closed two-ended Cartesian world while its meridian metric and both material end 2-jets stay fixed."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import qr
from scipy import sparse
import osqp
from c9e73f4a_cartesian_weld import MatrixBlend,top
class Cartesian:
    def __init__(self,s,q,r,base,edges,modes=8):
        self.s=s;self.q=q;self.r=r[:,None];self.base=base;self.edges=edges;self.modes=modes
        k=np.r_[[edges[0]]*3,edges,[edges[-1]]*3];self.sp=BSpline(k,np.eye(len(k)-4)[:,3:-3],3)
        self.orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2));self.n=3*self.sp.c.shape[1]*(modes+1)
        self.B,self.T=self.tables(s,q);self.scale=.035
    def tables(self,s,q):
        B=[self.sp(s,k) for k in range(3)];n=np.arange(self.modes+1);T=[]
        for j in range(3):
            k=n+1 if j==1 else n
            a=q[:,None]*k
            T.append((np.sin(a),np.cos(a)*k,-np.sin(a)*k*k) if j==1 else (np.cos(a),-np.sin(a)*k,-np.cos(a)*k*k))
        return B,T
    def field(self,z):
        c=z.reshape(3,self.B[0].shape[1],self.modes+1)
        return np.stack([self.base[l]+self.scale*np.stack([self.B[a]@c[j]@self.T[j][b].T for j in range(3)],axis=-1) for l,(a,b) in enumerate(self.orders)])
    def correction(self,z,s,q):
        B,T=self.tables(np.atleast_1d(s),q);c=z.reshape(3,B[0].shape[1],self.modes+1)
        return [self.scale*np.stack([(B[a]@c[j]@T[j][b].T)[0] for j in range(3)],axis=-1) for a,b in self.orders]
    def measure(self,z):
        c=z.reshape(3,self.B[0].shape[1],self.modes+1);ns,nq=len(self.s),len(self.q);L=np.empty((2,ns,nq));K=np.empty((ns,nq));D=np.empty_like(K)
        for i in range(0,ns,32):
            sl=slice(i,i+32);h=np.stack([self.base[l,sl]+self.scale*np.stack([self.B[a][sl]@c[j]@self.T[j][b].T for j in range(3)],axis=-1) for l,(a,b) in enumerate(self.orders)])
            L[:,sl],K[sl],D[sl]=MatrixBlend.measures(h,self.r[sl])
        return L,K,D
    def diag(self,z):
        l,k,d=self.measure(z);return np.array([abs(l).max(),k.max()*d.max(),d.max(),np.mean(l*l)**.5])
    def bending(self,indices):
        nrad=self.B[0].shape[1];nf=self.modes+1;coord,ij=np.divmod(indices,nrad*nf);rb,mode=np.divmod(ij,nf);H=np.zeros((len(indices),len(indices)));S=np.ones(len(indices));quad=np.gradient(self.s)/(self.s[-1]-self.s[0]);quad[[0,-1]]*=.5
        for j in range(3):
            for k in range(nf):
                ix=np.flatnonzero((coord==j)&(mode==k))
                if not len(ix):continue
                n=k+int(j==1);B,P,PP=[b[:,rb[ix]]*self.scale for b in self.B]
                d2=[PP,np.sqrt(2)*n*P/self.r,n*n*B/self.r**2];radial_energy=sum((v*quad[:,None]).T@v for v in d2);ang=.5 if n else 1.
                H[np.ix_(ix,ix)]=ang*radial_energy;largest=np.maximum.reduce([abs(v).max(axis=0) for v in d2]);S[ix]=np.minimum(1.,3/np.maximum(largest,.01))
        return H,S
    def linear(self,z,panels):
        L,K,D=self.measure(z);ij=[];br=[];typ=[];lens=[]
        for x,n,t in [(abs(L),830,0),(K,430,1),(D,160,2)]:
            extra=top(x,n);oy=np.abs(x)
            radial_chunks=np.array_split(np.arange(len(self.s)),min(23,len(self.s)));angular_chunks=np.array_split(np.arange(len(self.q)),8);support=[]
            for aa in radial_chunks if panels else ():
                for bb in angular_chunks:
                    tile=oy[...,aa[:,None],bb];at=np.unravel_index(tile.argmax(),tile.shape);idx0=(at[0],aa[at[-2]],bb[at[-1]]) if t==0 else (aa[at[-2]],bb[at[-1]]);support.append(np.ravel_multi_index(idx0,x.shape))
            idx=np.unravel_index(np.unique(np.r_[extra,np.asarray(support,dtype=int)]),x.shape);ij.extend(zip(idx[-2],idx[-1]));br.extend(idx[0] if t==0 else np.zeros(len(idx[-1]),int));typ.extend([t]*len(idx[-1]));lens.append(len(idx[-1]))
        ii,jj=np.array(ij).T;rr=self.r[ii,0];br=np.array(br);typ=np.array(typ);rows=np.arange(len(ii));c=z.reshape(3,self.B[0].shape[1],self.modes+1)
        V=np.stack([self.base[l,ii,jj]+self.scale*np.stack([np.einsum('ik,kl,il->i',self.B[a][ii],c[j],self.T[j][b][jj]) for j in range(3)],axis=-1) for l,(a,b) in enumerate(self.orders)])
        def read(h):
            v,k,d=MatrixBlend.measures(h,rr);return np.where(typ==0,v[br,rows],np.where(typ==1,k,d))
        v=read(V);J=np.zeros((len(v),self.n));n=self.n//3
        for j in range(3):
            for t,(a,b) in enumerate(self.orders):
                pert=V.copy();pert[t,:,j]+=1e-6;der=(read(pert)-v)/1e-6
                A=(self.B[a][ii,:,None]*self.T[j][b][jj,None,:]).reshape(len(ii),-1)
                J[:,n*j:n*(j+1)]+=self.scale*der[:,None]*A
        return tuple(np.split(J,np.cumsum(lens)[:-1])),tuple(np.split(v,np.cumsum(lens)[:-1]))
def fit(p,g,z,budget,steps=3,seed=0,save=None,kind='bending'):
    rng=np.random.default_rng(seed+3187)
    for it in range(steps):
        js,vs=p.linear(z,kind=='bending');G,B,C=js;a,b,c=vs;old=g.diag(z);train=p.diag(z);n=p.n
        # Expose the span of the dominant strain and physical curvature rows, plus a reproducible distributed supplement.
        inds=np.arange(n)
        if n>340:
            R=np.vstack([G[np.argsort(abs(a))[-85:]],.20*B[np.argsort(b)[-75:]],.55*C[np.argsort(c)[-15:]]])
            piv=qr(R,pivoting=True,mode='economic',check_finite=False)[2][:175]
            weights=np.sum(G*G,axis=0)+.01*np.sum(B*B,axis=0)+1e-6;weights[piv]=0;rest=rng.choice(n,165,replace=False,p=weights/weights.sum());inds=np.sort(np.r_[piv,rest]);G,B,C=[u[:,inds] for u in js]
        m=len(inds)
        if kind=='bending':
            bend,units=p.bending(inds);G=G*units;B=B*units;C=C*units;bend=bend*units[:,None]*units[None,:]
        else:bend=np.zeros((m,m));units=np.ones(m)
        A=np.vstack([np.c_[G,-np.ones(len(a)),np.zeros((len(a),2))],np.c_[-G,-np.ones(len(a)),np.zeros((len(a),2))],np.c_[B,np.zeros(len(b)),-np.ones(len(b)),np.zeros(len(b))],np.c_[C,np.zeros((len(c),2)),-np.ones(len(c))]])
        rhs=np.r_[-a,a,-b,-c];A=sparse.vstack([sparse.csc_matrix(A),sparse.eye(m+3)],format='csc');best=None
        settings=[(.09,.035,.00035,.02),(.23,.085,.00045,.08),(.50,.17,.001,.18)] if kind=='bending' else [(.12,.035,.00035,0.),(.32,.085,.00045,0.),(.60,.17,.001,0.)]
        for trust,w,reg,keep in settings:
            scale=1/len(a);H=scale*(G.T@G)+reg*np.eye(m)+keep*bend;obj=np.r_[scale*(G.T@a),1.,w*train[2],w*train[1]/train[2]]
            lo=np.r_[np.full(len(rhs),-np.inf),np.full(m,-trust),0.,0.,0.];up=np.r_[rhs,np.full(m,trust),1.002*train[0],1.0015*train[1]/train[2],min(1.001*train[2],max(train[2],budget))]
            qp=osqp.OSQP();qp.setup(P=sparse.block_diag((sparse.csc_matrix(H),sparse.csc_matrix((3,3))),format='csc'),q=obj,A=A,l=lo,u=up,max_iter=2600,verbose=False,eps_abs=6e-5,eps_rel=5e-5)
            ans=qp.solve();del qp
            if ans.x is None or not np.all(np.isfinite(ans.x)) or ans.info.status_val not in (1,2,7):continue
            dz=np.zeros(n);dz[inds]=ans.x[:m]*units
            for aa in ([1.,.5,.22,.09,.03] if kind=='coarse' else [1.,.5,.22,.09,.03,.009,.002]):
                zz=z+aa*dz;d=g.diag(zz)
                if not np.all(np.isfinite(d)) or d[0]>1.008*old[0] or d[1]>max(9.96,old[1])+.002 or d[2]>max(budget,old[2])+.0003:continue
                score=lambda u:u[0]+.16*max(0,u[1]-9.90)+.26*u[3]+1.5*max(0,u[2]-budget)
                if score(d)<score(old) and (best is None or score(d)<best[0]):best=score(d),zz,d
        if best is None:print('rejected Cartesian step',it,old.tolist(),flush=True);continue
        z=best[1]
        if save is not None:save(z,it,best[2])
        print('Cartesian step',it,old.tolist(),best[2].tolist(),flush=True)
    return z
