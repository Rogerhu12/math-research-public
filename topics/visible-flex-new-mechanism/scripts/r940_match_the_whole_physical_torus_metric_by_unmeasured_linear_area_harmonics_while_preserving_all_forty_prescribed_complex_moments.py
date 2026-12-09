"""Vary unmeasured density harmonics while keeping all forty chosen complex moments exactly fixed."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
from canonical_joint_normal import report


def features(q,k):
    a=2*np.pi*(q@k.T)
    return np.column_stack((np.cos(a),np.sin(a)))


class Fit:
    def __init__(self,p,n=8):
        d=np.load(p/'actual-common-exponential-moment-roots-with-entire-curvature-and-registered-world-witnesses.npz')
        a=np.load(p/'whole-positive-bicubic-harmonic-registration-of-the-physical-returned-torus.npz')
        f=np.load(p/'common-density-in-the-positive-actual-torus-harmonic-atlas.npz')
        self.d=d;self.h=d['H'];self.A=float(d['area']);self.r=2.63482161375/10
        low=d['matched_k'];both=set(map(tuple,np.vstack((low,-low))))
        extra=[(x,y) for x in range(n+1) for y in range(-n,n+1) if (x or y>0) and (x,y) not in both]
        self.k=np.vstack((low,np.array(extra,dtype=int)));self.nk=len(self.k);m=len(low)
        self.ids=np.r_[np.arange(m,self.nk),np.arange(self.nk+m,2*self.nk)]
        g=a['canonical_gram'][:,:,[0,1,1,2]].reshape(*a['canonical_u'].shape[:2],2,2)
        Q=np.linalg.inv(np.linalg.cholesky(np.linalg.inv(self.h)))
        self.lam=np.linalg.eigvalsh(Q@g@Q.T).reshape(-1,2)/self.A
        z=(a['canonical_u']+f['translation'][:,None]).reshape(-1,2)
        self.E=np.empty((len(z),2*self.nk),dtype=np.float32)
        for i in range(0,len(z),4096):self.E[i:i+4096]=features(z[i:i+4096],self.k)
        self.z=z;self.terminal=f['endpoint_signed']
        # Cutting on float32 features only proposes coefficients. Recheck the full grid in float64.
        self.seedgrid=np.indices((117,119)).reshape(2,-1).T/(117,119)
        self.seedm=features(self.seedgrid,self.k)
        self.seedlow=features(self.seedgrid,d['matched_k']);self.seedbase=features(self.seedgrid,d['base_k'])@d['base_coefficients']
        self.zc=(np.indices((69,75)).reshape(2,-1).T+(.23,.37))/(69,75)
        self.phi=features(self.zc,self.k)
        cos,sin=np.split(self.phi,2,axis=1)
        deriv=np.column_stack((-sin,cos))
        allk=np.vstack([self.k,self.k])
        self.dx=deriv*(2*np.pi*allk[:,0]);self.dy=deriv*(2*np.pi*allk[:,1])
        self.lap=self.phi*((2*np.pi)**2*np.einsum('ki,ij,kj->k',allk,self.h,allk))
        self.factor=self.r**2/(2*self.A)

    def initial(self,i):
        v=self.seedbase+self.seedlow@self.d['a_'+str(i)]
        w=np.exp(v);w/=w.mean()
        c=2*(w@self.seedm)/len(w)
        t=self.d['target_'+str(i)];m=len(t)//2
        c[:m]=2*t[:m];c[self.nk:self.nk+m]=2*t[m:]
        return c

    def curved(self,c,derivative):
        w=1+self.phi@c;P=self.lap@c;wx=self.dx@c;wy=self.dy@c
        grad=np.c_[wx,wy]@self.h
        num=w*P+grad[:,0]*wx+grad[:,1]*wy
        K=self.factor*num/w**3
        if not derivative:return w,K
        J=(w[:,None]*self.lap+(P-3*num/w)[:,None]*self.phi+
           2*(grad[:,0,None]*self.dx+grad[:,1,None]*self.dy))*((self.factor/w**3)[:,None])
        return w,K,J[:,self.ids]

    def data(self,c,accurate=False):
        if accurate:
            w=np.concatenate([1+features(self.z[i:i+4096],self.k)@c for i in range(0,len(self.z),4096)])
        else:w=1+self.E@c.astype(np.float32)
        if min(w)<=0: return 1.e5+abs(min(w)),w,np.ones_like(w),np.ones_like(w)
        l=1-self.lam[:,0]/w;h=self.lam[:,1]/w-1
        return float(max(np.max(l),np.max(h))),w,l,h

    def summarize(self,c,accurate=False):
        e=self.data(c,accurate)[0];w,K=self.curved(c,False)
        return np.array([e,np.max(abs(K)),w.min()])

    def optimize(self,i,out):
        c=self.initial(i);n=len(self.ids)
        baseline=self.summarize(c,True);history=[];previous=None
        # First restore a positive physical curvature margin, then reduce the registered tensor peak.
        for stage in (0,1):
            rad=.0028 if stage==0 else .002
            for it in range(18):
                e,w,l,h=self.data(c);dens,K,KJ=self.curved(c,True)
                kval=float(np.max(abs(K)));ids=np.argsort(-abs(K))[:950]
                # Last unknown is the epigraph for either curvature or full metric.
                rows=[];rhs=[]
                if stage==0:
                    rows.append(csr_matrix(np.c_[np.sign(K[ids,None])*KJ[ids],-np.ones(len(ids))]))
                    rhs.extend(-abs(K[ids]))
                else:
                    rows.append(csr_matrix(np.c_[np.sign(K[ids,None])*KJ[ids],np.zeros(len(ids))]))
                    rhs.extend(max(.952,kval+1e-6)-abs(K[ids]))
                ip=np.argsort(dens)[:200]
                rows.append(csr_matrix(np.c_[-self.phi[ip][:,self.ids],np.zeros(len(ip))]));rhs.extend(dens[ip]-.055)
                for value,sg,lam in ((l,1.,self.lam[:,0]),(h,-1.,self.lam[:,1])):
                    # Include extreme stations from each individual physical phase.
                    V=value.reshape(93,-1);width=14
                    j=np.argpartition(V,-width,axis=1)[:,-width:]+np.arange(93)[:,None]*V.shape[1]
                    jj=np.unique(np.r_[j.ravel(),np.argpartition(value,-350)[-350:]])
                    D=(sg*lam[jj]/w[jj]**2)[:,None]*self.E[jj][:,self.ids]
                    if stage==1:
                        rows.append(csr_matrix(np.c_[D,-np.ones(len(jj))]));rhs.extend(-value[jj])
                    else:
                        rows.append(csr_matrix(np.c_[D,np.zeros(len(jj))]));rhs.extend(e+.018-value[jj])
                bounds=[(-rad,rad)]*n+[(0,None)]
                v=linprog(np.r_[np.zeros(n),1.],A_ub=vstack(rows),b_ub=np.asarray(rhs),bounds=bounds,
                    method='highs',options=dict(time_limit=90.))
                if not v.success:break
                best=None
                for hstep in (1.,.5,.25,.125,.0625):
                    trial=c.copy();trial[self.ids]+=hstep*v.x[:-1]
                    s=self.summarize(trial);ee,kk,ww=s
                    if ww<=.045:continue
                    if stage==0:ok=kk<kval-2e-6 and ee<=e+.023;score=kk
                    else:ok=ee<e-1e-6 and kk<=max(.955,kval+3e-6);score=ee
                    if ok and (best is None or score<best[0]):best=score,hstep,trial,s
                if best is None:
                    rad*=.5
                    if rad<1.5e-5:break
                    continue
                _,step,c,s=best;history.append([stage,it,step,*s])
                print('fixed all forty actual torus density moments',i,history[-1],flush=True)
                if stage==0 and s[1]<.93:break
            if stage==0 and self.summarize(c)[1]>1.003:break
        end=self.summarize(c,True)
        np.savez_compressed(out/f'positive-linear-density-with-all-forty-harmonic-moments-{i}.npz',k=self.k,c=c,H=self.h,
            area=self.A,r=self.r,fixed_k=self.d['matched_k'],target=self.d['target_'+str(i)],terminal_marks=self.terminal,
            baseline=baseline,final=end,history=history)
        return dict(label=i,initial=baseline.tolist(),final=end.tolist(),events=history,terminal=self.terminal.tolist())


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    f=Fit(p);ans=[]
    # Full observed target, half target, and the original positive-curvature quarter target.
    for i in (1,3,4):
        ans.append(f.optimize(i,out))
        report(out,'torus-density-high-harmonics-only-with-all-forty-observed-modes-fixed.json',ans)
        print('a physical torus density retaining the prescribed forty complex moments',ans[-1]['label'],
              ans[-1]['initial'],ans[-1]['final'],flush=True)


if __name__=='__main__':main()
