"""Sequential minimax design of the actual closed Cartesian surface and its radial metric."""
import json, sys, os
import numpy as np
from scipy import sparse
from scipy.optimize import linprog

class World:
    def __init__(self, prefix):
        meta=json.load(open(prefix+'.json'))
        self.Q=meta['Q']
        self.n=meta['n']
        self.s=np.array(meta['s'])
        self.w=np.ones(self.Q+1)/self.Q
        self.w[[0,-1]]*=.5
        self.grid=np.fromfile(prefix+'.dat',dtype='<f8').reshape(len(self.s),self.Q+1,6,3)
        self.inputs=[]
        ang=np.array(meta['ang'])
        for dirs in meta['dirs']:
            ids=np.array([v['id'] for v in dirs],dtype=int)
            axes=np.array([v['ax'] for v in dirs],dtype=int)
            jj=np.array([v['j'] for v in dirs],dtype=int)
            radial=np.asarray([v['d'] for v in dirs]).reshape(-1,3)
            angular=ang[:,axes,jj,:]
            db=np.stack([radial[:,a]*angular[:,:,b] for a,b in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]],axis=2)
            self.inputs.append((ids,axes,db))
        self.metric=meta['metric']
    def state(self,x,i):
        ids,axes,B=self.inputs[i]
        jet=self.grid[i].copy()
        for t in range(3):
            sel=axes==t
            jet[:,:,t]+=np.einsum('qdh,d->qh',B[:,sel,:],x[ids[sel]],optimize=False)
        X,V,U,W,M,Z=jet.transpose(1,0,2)
        dot=lambda a,b: np.einsum('qi,qi->q',a,b)
        E,F,G=dot(V,V),dot(V,U),dot(U,U)
        N=np.cross(U,V)
        det=dot(N,N)
        if np.min(det)<=0:raise ValueError('singular world')
        N=N/np.sqrt(det)[:,None]
        l,m,n=dot(W,N),dot(M,N),dot(Z,N)
        me,mg=self.metric[i] or (self.w@E,self.w@G)
        norm=np.sqrt(me*mg)
        er,fr,gr=E/me-1,F/norm,G/mg-1
        t=(er+gr)/2; a=(er-gr)/2; d=np.maximum(1e-18,np.hypot(a,fr))
        H=(l*G+n*E-2*m*F)/(2*det)
        sp=np.maximum(1e-13,np.sqrt(np.maximum(0,H*H-(l*n-m*m)/det)))
        pos,neg=H+sp,H-sp
        rad=np.linalg.norm(X,axis=1)
        val=np.stack([t+d,d-t,pos,-neg,rad])
        return val,(jet,N,E,F,G,l,m,n,det,me,mg,norm,er,fr,gr,d,a,H,rad)
    def linearize(self,x,build=True):
        info=[self.state(x,i) for i in range(len(self.s))]
        v=np.stack([p[0] for p in info])
        maxima=v.max(axis=(0,2)); thresholds=[max(.004,max(maxima[:2])*.55)]*2+[max(3.58,max(maxima[2:4])-.65)]*2+[1.258]
        if not build:return np.array([max(maxima[:2]),max(maxima[2:4]),maxima[4]])
        vls=[]; rowidx=[]; colidx=[]; rhs=[];irow=0
        for i,(vals,data) in enumerate(info):
            ids,ax,B=self.inputs[i]
            if not ids.size:continue
            jet,N,E,F,G,l,m,n,det,me,mg,norm,er,fr,gr,d,a,H,rad=data
            X,V,U,W,M,Z=jet.transpose(1,0,2);B0,Bv,Bu,Bvv,Buv,Buu=B.transpose(2,0,1)
            de=2*V[:,ax]*Bv;dg=2*U[:,ax]*Bu;df=V[:,ax]*Bu+U[:,ax]*Bv
            dem,dgm=(np.zeros_like(ids),np.zeros_like(ids)) if self.metric[i] else (self.w@de,self.w@dg)
            der=(de-(1+er[:,None])*dem)/me;dgr=(dg-(1+gr[:,None])*dgm)/mg
            dfr=df/norm-fr[:,None]*(dem/me+dgm/mg)/2
            dmid=(der+dgr)/2
            dd=(a[:,None]*(der-dgr)/2+fr[:,None]*dfr)/d[:,None]
            Qv=(G[:,None]*Bv-F[:,None]*Bu)/det[:,None]
            Qu=(E[:,None]*Bu-F[:,None]*Bv)/det[:,None]
            def db(S,T):
                return N[:,ax]*(T-(S*V).sum(1)[:,None]*Qv-(S*U).sum(1)[:,None]*Qu)
            dl,dm,dn=db(W,Bvv),db(M,Buv),db(Z,Buu)
            def dk(k):
                p=(n-k*G)[:,None]*(dl-k[:,None]*de)+(l-k*E)[:,None]*(dn-k[:,None]*dg)-2*(m-k*F)[:,None]*(dm-k[:,None]*df)
                return -p/(2*(k-H)*det)[:,None]
            D=(dmid+dd,dd-dmid,dk(vals[2]),-dk(-vals[3]),X[:,ax]*B0/rad[:,None])
            for u,th in enumerate(thresholds):
                keep=np.flatnonzero(vals[u]>=th)
                # Preserve all high rows in angle. Small maxima are covered by the trust step.
                if not len(keep):continue
                # For each ring, extrema and a coarse background control coupled geometry.
                peak=keep[(vals[u,keep]>=vals[u,np.maximum(0,keep-1)])&(vals[u,keep]>=vals[u,np.minimum(self.Q,keep+1)])]
                keep=np.union1d(peak,keep[::9])
                nr=len(keep);val=D[u][keep].ravel();rows=np.repeat(irow+np.arange(nr),ids.size);cols=np.tile(ids,nr)
                sel=abs(val)>1e-12
                vls.extend([val[sel],-np.ones(nr)]);rowidx.extend([rows[sel],irow+np.arange(nr)])
                colidx.extend([cols[sel],np.full(nr,self.n+(0 if u<2 else (1 if u<4 else 2)))])
                rhs.extend(-vals[u,keep]);irow+=nr
        mat=sparse.coo_matrix((np.concatenate(vls),(np.concatenate(rowidx),np.concatenate(colidx))),shape=(irow,self.n+3)).tocsr()
        return np.array([max(maxima[:2]),max(maxima[2:4]),maxima[4]]),mat,np.asarray(rhs)

def solve(prefix, seed, out, steps, wc, wr, trust):
    w=World(prefix)
    x=np.array(json.load(open(seed))['x'])
    if len(x)!=w.n:raise ValueError('basis mismatch')
    obj=np.r_[np.zeros(w.n),1,wc,wr];goalC=3.81;goalR=1.284
    scalar=lambda g:g[0]+wc*max(g[1]-goalC,0)+wr*max(g[2]-goalR,0)
    hist=[]
    for t in range(steps):
        g,A,b=w.linearize(x)
        prev=scalar(g)
        res=linprog(obj,A_ub=A,b_ub=b,bounds=[(-trust,trust)]*w.n+[(0,None),(goalC,None),(goalR,None)],method='highs-ds',options={'threads':1,'parallel':False})
        if not res.success:raise ValueError(res.message)
        dx=res.x[:w.n];best=(prev,0,g)
        for frac in [1,.5,.25,.125,.0625]:
            gg=w.linearize(x+frac*dx,False);score=scalar(gg)
            if score<best[0]:best=(score,frac,gg)
        _,frac,gg=best
        if frac:x+=frac*dx
        rec=[t,list(gg),trust,frac];hist.append(rec);print(json.dumps(rec),flush=True)
        json.dump(dict(x=x.tolist(),hist=hist),open(out,'w'))
        trust=min(.008,trust*1.22) if frac>=.5 else trust*.66
        if trust<2e-7:break
if __name__=='__main__':
    solve(*sys.argv[1:4],int(sys.argv[4]),*map(float,sys.argv[5:8]))
