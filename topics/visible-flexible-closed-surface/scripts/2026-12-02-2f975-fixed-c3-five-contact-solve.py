"""Price joint Gram, signed-curvature and branch contacts in the five-time physical normal factors."""
import argparse
from copy import copy
import ctypes
import gc
import importlib
import json
from pathlib import Path
import resource

import numpy as np
from scipy.linalg import cho_solve_banded
from scipy.optimize import linprog

F=importlib.import_module('2026-12-02-2f975-fixed-c3-five-time-columns')
C,T,G,D,A,L,S=F.C,F.T,F.G,F.D,F.A,F.L,F.S

class StoredSupport(A.Grid):
    def score(self,c,pricing=False):
        r,sites=super().score(c,pricing)
        if self.fixed['peak']>r['peak']:
            r['peak']=self.fixed['peak'];r['at']=self.fixed['at']
        for name in ('K','offset','D'):r[name]=max(r[name],self.fixed[name])
        for name in ('support','rho'):r[name]=min(r[name],self.fixed[name])
        return r,sites

def compact(g,c):
    inside=[];outside=[]
    for j,t,rb,y,e,gg in g.records:
        active=np.any(rb[0]!=0,axis=1)|np.any(rb[1]!=0,axis=1)|np.any(rb[2]!=0,axis=1)
        for mask,where in ((active,inside),(~active,outside)):
            if np.any(mask):
                where.append((j,t[mask],[z[mask] for z in rb],y[mask],e[mask],gg[mask]))
    g.records=outside
    fixed=g.score(c)[0]
    new=StoredSupport.__new__(StoredSupport);new.__dict__.update(g.__dict__)
    new.fixed=fixed;new.records=inside
    return new

def active_lp(A0,b,n,trust):
    gram=np.where(A0[:,-1]<0)[0];hard=np.where(A0[:,-1]==0)[0]
    selected=set(gram[np.argsort(b[gram])[:75]].tolist())
    relative=b[hard]/np.maximum(1e-16,np.max(abs(A0[hard,:-1]),axis=1))
    selected.update(hard[np.argsort(relative)[:75]].tolist())
    answer=None
    for exchange in range(9):
        ix=np.array(sorted(selected))
        answer=linprog(np.r_[np.zeros(n),1.],A_ub=A0[ix],b_ub=b[ix],bounds=[(-trust,trust)]*n+[(0,None)],
                       method='highs-ds',options={'threads':1})
        if not answer.success:break
        v=A0@answer.x-b
        violated=np.flatnonzero(v>2e-10)
        if not len(violated):break
        new=violated[np.argsort(-v[violated])[:32]]
        before=len(selected);selected.update(new.tolist())
        if len(selected)==before:break
    return answer

def gram_rays(g):
    h,hu=g.harm[:2];priced=[]
    for j,t,rb,base,e,gg in g.records:
        v=base[...,1,:]/np.sqrt(e)[...,None];u=base[...,2,:]/np.sqrt(gg)[...,None]
        a=A.dd(v,v)-1;b=A.dd(v,u);d=A.dd(u,u)-1
        mid=(a+d)/2;radius=np.hypot((a-d)/2,b);angle=np.arctan2(2*b,a-d)/2
        for sig in (1,-1):
            values=sig*mid+radius;ii,kk=np.unravel_index(values.argmax(),values.shape)
            theta=angle[ii,kk]+(np.pi/2 if sig<0 else 0.)
            x,y=np.cos(theta),np.sin(theta);tangent=2*sig*(x*v[ii,kk]+y*u[ii,kk])
            jac=np.outer(rb[1][ii],(h[kk]@tangent)*x/np.sqrt(e[ii,0]))
            jac+=np.outer(rb[0][ii],(hu[kk]@tangent)*y/np.sqrt(gg[ii,0]))
            priced.append((float(values[ii,kk]),j,sig,-jac))
    # Independent positions and signs on each sheet keep contacts at both
    # repaired circles and the farther radial peaks in the natural unit norm.
    ret=[]
    for j in (0,5,1,4):
        for sig in (1,-1):
            a=sorted((x for x in priced if x[1]==j and x[2]==sig),key=lambda x:-x[0])
            if a and a[0][0]>.55*max(x[0] for x in priced):ret.append(a[0][3])
    return ret

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('native','reference','overlay','previous','out'):p.add_argument(n,type=Path)
    p.add_argument('--steps',type=int,default=4);p.add_argument('--damping',type=float,default=3e-6)
    a=p.parse_args();old=F.load(a.native,a.reference,a.overlay,a.previous)
    base,s,phy,ix=old.base,old.s,old.phy,old.ix;c=old.c.copy();zero=np.zeros_like(c[0]);n=2*phy.n-1
    a.out.mkdir(exist_ok=True,parents=True)
    specs=[(256,103,0.,0.,False),(256,106,.5,0.,False),(268,109,.217,0.,False),
          (521,129,.7291,0.,False),(601,143,.3511,0.,False),(757,157,.417,0.,False),
          (257,108,.411,np.pi/9,True),(287,107,.333,np.pi/6,True),(311,119,.283,np.pi/3,True),
          (369,127,.619,np.pi/14,True),(411,137,.517,0.,True),(313,113,.862,5*np.pi/18,True),
          (383,131,.118,np.pi/18,True),(339,121,.781,2*np.pi/9,True),
          (581,133,.529,7*np.pi/36,True),(471,139,.269,11*np.pi/36,True)]
    hs=[row[3] for row in specs];grids=[]
    for sp in specs:
        g=T.grid(base,s,phy,ix,*sp);g.harm=[F.harmonics(phy,g.u,b) for b in range(3)]
        F.install(g,F.mix(c,sp[3]));grids.append(compact(g,zero));del g
        gc.collect();ctypes.CDLL(None).malloc_trim(0)
        print(json.dumps(dict(stage='mesh',index=len(grids),maxrss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)),flush=True)
    phase=sorted(set(hs));guard=[];hold=[]
    for h in phase:
        for nr,nu,group in ((9,95,guard),(17,227,hold)):
            b=C.band(base,s,phy,ix,h,nr,nu)
            b.blocks=[(rb,[az[:,:n] for az in hh],yy) for rb,hh,yy in b.blocks];group.append(b)
    def low(x):return min(v for b,h in zip(hold,phase,strict=True) for v in b.data(F.mix(x,h)))
    rows=[g.score(zero)[0] for g in grids];say=lambda st,**kw:print(json.dumps(dict(stage=st,**kw)),flush=True)
    say('start',parent=old.physical,metric=old.metric_id,controls=c.size,peak=max(r['peak'] for r in rows),low=low(c),specs=specs)
    for it in range(a.steps):
        peak=max(r['peak'] for r in rows);contact=[];bounds=[]
        for g,h in zip(grids,hs,strict=True):
            contact.extend((h,ray) for ray in gram_rays(g))
            gap,J=G.curvature_constraints([g],zero,2.6996)
            if len(gap):contact.append((h,J.getrow(int(gap.argmin())).toarray().reshape(zero.shape)))
            del J
        floor=min(.00019,.88*low(c));branches=[]
        for b,h in zip(guard,phase,strict=True):
            _,vals,J=b.data(F.mix(c,h),True)
            # Every low true row is kept for nonlinear evaluation. In the
            # LP use the most restrictive representative from consecutive
            # runs of eight adjacent rows to bound memory.
            count=len(vals)//8;idx=8*np.arange(count)+np.argmin(vals[:8*count].reshape(count,8),axis=1)
            if count*8<len(vals):idx=np.r_[idx,count*8+np.argmin(vals[count*8:])]
            branches.append((h,vals[idx],J[idx].copy()));del J
            contact.append((h,branches[-1][2].getrow(int(np.argmin(vals[idx]))).toarray().reshape(zero.shape)))
        seed=np.stack([g.ravel() for h,g in contact]);ww=np.stack([F.weights(h) for h,g in contact])
        pool=np.zeros((len(contact)+5,*c.shape))
        for order in range(5):
            gs=[]
            for i in (0,6,7,8,11):
                wt=F.weights(hs[i])[order]
                if abs(wt)<1e-10:continue
                g=copy(grids[i]);g.harm=[h*wt for h in g.harm];gs.append(g)
            op=D.System(gs,zero,4.,a.damping)
            dc,info,sc,fac=op.solve_banded(return_factor=True);del op
            rhs=seed*(ww[:,order,None]*sc[None,:])
            x=cho_solve_banded((fac,True),rhs.T,check_finite=False).T*sc[None,:]
            pool[:len(seed),order]=x.reshape(-1,*zero.shape)
            pool[len(seed)+order,order]=dc
            del fac,x,rhs
        norm=np.max(abs(pool),axis=(1,2,3));keep=norm>1e-16;pool=pool[keep]/norm[keep,None,None,None]*1e-4;ng=len(pool)
        def activate(h):return np.einsum('t,dtrm->drm',F.weights(h),pool,optimize=True)
        cuts=[];rhs=[]
        for g,h in zip(grids,hs,strict=True):
            dirs=activate(h);_,cc=L.contacts(g,zero,dirs,peak)
            if cc:
                v=np.array([r[0] for r in cc]);J=np.stack([r[1] for r in cc])
                cuts.append(np.column_stack((J,-np.ones(len(v)))));rhs.append(-v)
        for g,h in zip(grids,hs,strict=True):
            gap,J=G.curvature_constraints([g],zero,2.6996)
            if len(gap):
                ds=activate(h);m=J@ds.reshape(ng,-1).T
                cuts.append(np.column_stack((-m,np.zeros(len(gap)))));rhs.append(gap)
            del J
        for h,gap,J in branches:
            ds=activate(h);m=J@ds.reshape(ng,-1).T
            cuts.append(np.column_stack((-m,np.zeros(len(gap)))));rhs.append(gap-floor)
        AA=np.concatenate(cuts);dd=np.concatenate(rhs);del cuts,rhs,bounds,branches
        best=None
        for trust in (.15,.5,1.5,4.):
            lin=active_lp(AA,dd,ng,trust)
            if not lin.success:continue
            d=np.einsum('i,itrm->trm',lin.x[:-1],pool,optimize=True)
            for alpha in (1.,.65,.35,.17,.08,.035,.015,.006,.002):
                update=d*alpha;lo=low(c+update)
                if lo<floor:continue
                rr=[]
                for g,h in zip(grids,hs,strict=True):
                    r=g.score(F.mix(update,h))[0]
                    if r['peak']>=peak or r['K']>=2.7 or r['support']<=.370 or r['rho']<=.4 or r['offset']>=1.8 or r['D']>=3.70:break
                    rr.append(r)
                if len(rr)!=len(grids):continue
                value=max(r['peak'] for r in rr)
                if best is None or value<best[0]:best=(value,update,lo,rr,alpha,trust,lin.fun)
                break
        if best is None:say('stopped',step=it+1,peak=peak,low=low(c));break
        value,update,lo,rows,alpha,trust,pred=best;c+=update
        for g,h in zip(grids,hs,strict=True):F.install(g,F.mix(update,h))
        f=F.Family(base,s.spans,phy.n-1,c);path=a.out/f'step-{it+1}.npz';temp=path.with_suffix('.tmp.npz')
        np.savez(temp,c=c,k=base.k,spans=s.spans,degree=phy.n-1,metric=f.metric_id,physical=f.physical);temp.replace(path)
        say('accepted',step=it+1,peak=value,low=lo,rows=rows,physical=f.physical,archive=S.sha(path),
            alpha=alpha,trust=trust,predicted=pred,green_rays=len(contact),directions=ng)
        del AA,dd,pool,seed
if __name__=='__main__':main()
