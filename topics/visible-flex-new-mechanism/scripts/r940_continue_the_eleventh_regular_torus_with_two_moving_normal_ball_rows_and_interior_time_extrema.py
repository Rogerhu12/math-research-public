"""Exchange actual two-foot rolling contacts and interior time extrema on the
saved whole-torus solution. The time basis releases additional world fields."""
import json,pathlib
from functools import lru_cache
import numpy as np
import scipy.sparse as sparse
from scipy.spatial import cKDTree
from scipy.optimize import minimize_scalar
import clarabel
import r940_restore_the_sixth_regular_torus_state_and_exchange_its_actual_fine_focal_and_metric_active_sets as prev
pa=prev.pa
class PeriodicMovie(prev.Exchange):
    def __init__(self,states,ns,nu,L):
        super().__init__(states,ns,nu,L)
        self.extra_cols=np.r_[np.arange(39),39+np.arange(5),39+self.nm+np.arange(5)]
        self.nvar=3*self.block+2*len(self.extra_cols)
    def weights(self,j):
        x=self.O[j].h/.7;p=4*x*(1-x);y=2*x-1
        return np.array([1.,x,p]),np.array([p*y,p*(7*y*y-1)/3])
    def alpha(self,v,j):
        w,z=self.weights(j);n=3*self.block;out=w@v[:n].reshape(3,self.block)
        out[self.extra_cols]+=z@v[n:].reshape(2,-1)
        return self.sc*out
    def totjac(self,local,j):
        w,z=self.weights(j);a=local*self.sc
        return np.concatenate([np.kron(w,a),np.kron(z,a[:,self.extra_cols])],axis=1)
    def ball_rows(self,v):
        result=[];bounds=[];worst=np.full(3,np.inf)
        for j,raw in enumerate(self.M):
            X=raw[0];N=raw[3];cf=self.alpha(v,j)[:39].reshape(13,3)
            phi,g=pa.physbasis(X,self.anchors[j]);Y=X+phi@cf
            M=np.eye(3)[None]+np.einsum('pbi,bj->pji',g,cf);inv=np.linalg.inv(M)
            n=pa.apply(inv.swapaxes(-1,-2),N);ln=np.linalg.norm(n,axis=1);n/=ln[:,None]
            sig=pa.R;trees={s:cKDTree(Y+s*sig*n) for s in (-1,0,1)}
            for gate,(l,r) in enumerate(((1,0),(-1,0),(1,-1))):
                thresh=abs(l-r)*sig
                ds,ii=trees[r].query(Y+l*sig*n,k=8)
                a=np.repeat(np.arange(len(X)),ds.shape[1]);b=ii.ravel();d=ds.ravel()
                mask=(a!=b)&(d<thresh+.024)
                a=a[mask];b=b[mask];d=d[mask]
                if not len(a):continue
                chord=np.linalg.norm(Y[a]-Y[b],axis=1);scale=np.clip(chord**2,.025,2.)
                cost=(d-thresh)/scale;worst[gate]=min(worst[gate],cost.min())
                # Keep the most nearly active contact in each physical patch.
                patch=(a//self.nu//12)*8+((a%self.nu)*8//self.nu)
                ii=np.lexsort((cost,patch));first=np.r_[True,np.diff(patch[ii])!=0]
                choose=ii[first];choose=choose[cost[choose]<.022]
                a=a[choose];b=b[choose];d=d[choose];scale=scale[choose]
                if not len(a):continue
                dr=(Y[a]+l*sig*n[a]-Y[b]-r*sig*n[b])/d[:,None]
                def load(ids,sign):
                    dn=dr-(n[ids]*dr).sum(1)[:,None]*n[ids]
                    tang=pa.apply(inv[ids],dn)
                    gh=(g[ids]*tang[:,None]).sum(2)
                    return phi[ids,...,None]*dr[:,None]-sign*sig*gh[...,None]*n[ids,None,:]
                J=(load(a,l)-load(b,r)).reshape(len(a),39)/scale[:,None]
                rows=self.totjac(np.column_stack((J,np.zeros((len(a),2*self.nm)))),j)
                result.append(np.column_stack((-rows,np.zeros(len(a)))));bounds.append((d-thresh)/scale-.000015)
        return np.vstack(result),np.concatenate(bounds),worst.tolist()
def choose_times(P,states,L,v):
    training=PeriodicMovie(states,96,32,L);idx=np.arange(training.ns*training.nu);p=[];k=[]
    for j in range(training.nt):
        p.append(training.composed(j,v,idx)['G']);k.append(abs(training.shape(j,v,idx,False)[0]).max(axis=1))
    k=np.asarray(k);p=np.asarray(p);peak,vec=pa.pair_extrema(p)
    sites=np.argpartition(peak,-28)[-28:];vv=vec[sites]
    Ray=np.log(p[:,sites,0]*vv[:,0]**2+2*p[:,sites,1]*vv[:,0]*vv[:,1]+p[:,sites,2]*vv[:,1]**2)
    ks=np.unique(np.argsort(k.max(axis=0))[-28:]);cur=k[:,ks]
    @lru_cache(maxsize=60)
    def oracle(h):
        o=pa.RegularOracle(P,h,-.495*h,6)
        return PeriodicMovie([o],96,32,L)
    windows={}
    for typ,arr,where in [('ray',Ray,sites),('focal',cur,ks)]:
        for sign in ((1,-1) if typ=='ray' else (1,)):
            x=sign*arr
            for col in range(x.shape[1]):
                m=int(np.argmax(x[:,col]))
                if m==0 or m==len(x)-1:continue
                key=(typ,m,sign)
                ridge=x[m,col]-.5*(x[m-1,col]+x[m+1,col])
                if key not in windows or ridge>windows[key][0]:windows[key]=(ridge,int(where[col]),col)
    found=[]
    for (typ,m,sign),(_,site,col) in sorted(windows.items(),key=lambda z:-z[1][0])[:10]:
        def loss(h):
            model=oracle(float(h));i=np.array([site])
            if typ=='focal':return -abs(model.shape(0,v,i,False)[0]).max()
            g=model.composed(0,v,i)['G'][0];d=vv[col]
            return -sign*np.log(g[0]*d[0]**2+2*g[1]*d[0]*d[1]+g[2]*d[1]**2)
        sol=minimize_scalar(loss,bounds=((m-1)/80,(m+1)/80),method='bounded',options={'xatol':5e-5,'maxiter':16})
        found.append(dict(kind=typ,old=m/80,time=float(sol.x),material=site,value=float(-sol.fun)))
    return found
def main():
    book=np.load(next(pathlib.Path('.').rglob('continued-regular-torus-after-fine-focal-exchange.npz')))
    P=pa.bsh.prep(384,12288);L=P[3];old=book['phase'];fullbase=[pa.RegularOracle(P,h,-.495*h,6) for h in old]
    small=PeriodicMovie(fullbase[::2],96,32,L);v=np.r_[book['final'],np.zeros(small.nvar-len(book['final']))]
    original=PeriodicMovie(fullbase,192,48,L);check=original.trial(v,1.);assert abs(check['pair_log']-.5271371027631964)<2e-8
    th=choose_times(P,fullbase,L,v);more=np.unique([round(float(a['time']),6) for a in th])
    new={float(h):o for h,o in zip(old,fullbase)}
    for h in more:
        if min(abs(h-old))>1e-5:new[h]=pa.RegularOracle(P,h,-.495*h,6)
    hs=np.asarray(sorted(new));oo=[new[h] for h in hs]
    fit=PeriodicMovie(oo,192,48,L);row=fit.trial(v,1.);base=row.copy();hist=[v.copy()];reports=[];n=fit.nvar
    print('INTERIOR',json.dumps(dict(critical=th,baseline=base),separators=(',',':')),flush=True)
    for step in range(5):
        M,b,_,_=small.constraints(v,np.array([],dtype=int));E,e,ex=fit.extra(v);B,bb,br=fit.ball_rows(v)
        M=sparse.vstack((sparse.csc_matrix(M),sparse.csc_matrix(E),sparse.csc_matrix(B),sparse.hstack((sparse.eye(n),sparse.csc_matrix((n,1)))),
             sparse.hstack((-sparse.eye(n),sparse.csc_matrix((n,1))))),format='csc')
        b=np.r_[b,e,bb,np.full(2*n,.34)];q=sparse.diags(np.r_[np.full(n,.0025),0.],format='csc')
        settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_threads=1;settings.max_iter=110
        sol=clarabel.DefaultSolver(q,np.r_[np.zeros(n),1.],M,b,[clarabel.NonnegativeConeT(len(b))],settings).solve()
        rec=dict(step=step,status=str(sol.status),rows=len(b),balls=len(bb),baseline_ball_ratios=br,attempts=[],accepted=None);reports.append(rec)
        if str(sol.status) not in ('Solved','AlmostSolved'):break
        dv=np.asarray(sol.x[:n]);rec['predict']=float(sol.x[-1])
        for alpha in (1.,.74,.52,.34,.21,.125,.07,.035,.016,.007,.003):
            test=fit.trial(v+alpha*dv,1.);rec['attempts'].append(dict(alpha=alpha,**test))
            if pa.admissible(test,row):
                v+=alpha*dv;row=test;hist.append(v.copy());rec['accepted']=alpha;break
        print('STEP',json.dumps(rec,separators=(',',':')),flush=True)
        if rec['accepted'] is None:break
    save=PeriodicMovie(oo,96,32,L);ids=np.arange(96*32)
    six=np.stack([save.six(j,v,ids).reshape(96,32,6,3) for j in range(save.nt)])
    np.savez_compressed('actual-torus-after-interior-time-and-normal-contact-exchange.npz',final=v,history=np.array(hist),phase=hs,modes=book['modes'],extra=fit.extra_cols,six=six,
                material_s=save.s.reshape(96,32)[:,0],material_u=save.u.reshape(96,32)[0])
    verification=PeriodicMovie([pa.RegularOracle(P,h,-.495*h,6) for h in np.linspace(0,.7,113)],216,60,L).trial(v,1.)
    with open('interior-temporal-extrema-and-rolling-contact-directions-on-the-regular-torus.json','w') as f:
        json.dump(dict(restored=check,base=base,final=row,verification=verification,critical=th,steps=reports),f)
    print('RESULT '+json.dumps(dict(restored=check,base=base,final=row,verification=verification,critical=th,steps=[(x['status'],x['accepted'],x['balls'])for x in reports]),separators=(',',':')))
if __name__=='__main__':main()
