"""Unsaturated all-time Gram changes, full local Cartesian variations and actual obstacle exchange."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,eye,vstack,hstack
import atlas
import active
import mass
import harm_world
from sections import signed_witness
from signed import direction

N=9
NC=atlas.NC


class Batch:
    def __init__(self,family,controls,ts,mat,geo,rows=False):
        self.mat=mat;self.geo=geo;self.ts=ts;self.st=[];self.d=[];self.g=[];self.rows=[];self.W=[]
        for i,t in enumerate(ts):
            o=atlas.State(family,float(t),active.hats(t)@controls);w,g=o.metric(mat)
            res=o.geometry(geo,None if i==0 else r,rows)
            if rows:info,load=res;self.rows.append(load)
            else:info=res
            if i==0:r=info['D']/10
            self.d.append(info);self.st.append(o);self.W.append(w);self.g.append(g)
        self.g=np.array(self.g)
        ns=len(mat.y);self.maxlog=np.full(ns,-1.);self.high=np.zeros(ns,int);self.low=np.zeros(ns,int);self.perpair=[]
        for i,g in enumerate(self.g):
            for j,h in enumerate(self.g[:i]):
                dr,_,_=direction(g,h);sel=dr>self.maxlog
                self.maxlog[sel]=dr[sel];self.high[sel]=i;self.low[sel]=j
                p=int(np.argmax(dr));self.perpair.append((dr[p],i,j,p))
        self.wits=[signed_witness(self.W[0][:,0],self.W[-1][:,0],k) for k in (1,-1)]
        p=int(np.argmax(self.maxlog));D=self.d[0]['D']
        self.info=dict(pair=float(self.maxlog[p]),p90=float(np.quantile(self.maxlog,.9)),mean=float(self.maxlog.mean()),
                       worst=[float(ts[self.high[p]]),float(ts[self.low[p]]),mat.y[p].tolist()],
                       D0=D,D1=self.d[-1]['D'],macro=[w['lower']/D for w in self.wits],
                       focal=max(o['focal'] for o in self.d),ball=min(o['ball'] for o in self.d),
                       distinct=min(o['distinct'] for o in self.d),area_error=max(abs(o['area_error']) for o in self.d),
                       min_material_jac=min(o['min_material_jac'] for o in self.d))


def propose(B,trust,extra):
    n=N*NC;rows=[];lim=[];typ=[]
    def ext(i,v):
        q=active.hats(B.ts[i]);return (q[:,None]*v[None]).ravel()
    def add(v,b,t=0):
        rows.append(v);lim.append(b);typ.append(t)
    D=B.info['D0'];r=.1*D
    dd=ext(0,B.rows[0][0]);de=ext(len(B.ts)-1,B.rows[-1][0]);add(dd-de,B.info['D1']-D-.085)
    for i,(_,fc,bc) in enumerate(B.rows):
        for k,v in fc:add(r*ext(i,v)+.1*k*dd,.992-r*k)
        for score,v,dr in bc:add(-ext(i,v)-.1*dr*dd,score-.002)
    x=B.W[0][:,0];y=B.W[-1][:,0]
    for w in B.wits:
        ids=np.array(w['labels']);wt=np.array(w['weights']);wt/=wt.sum()
        T=np.array(w['T']);p=np.array(w['translation']);v=wt[:,None]*(x[ids]@T+p-y[ids])/w['lower']
        L=np.zeros((len(ids),6,3));L[:,0]=v@T.T;di=ext(0,B.st[0].load(B.mat,ids,L,B.W[0]))
        L[:,0]=-v;df=ext(len(B.ts)-1,B.st[-1].load(B.mat,ids,L,B.W[-1]))
        add(.304*dd-di-df,w['lower']-.304*D)
    candidates={(int(i),int(j),p) for p,(i,j) in enumerate(zip(B.high,B.low))}
    for val,i,j,p in sorted(B.perpair,reverse=True)[:60]:candidates.add((i,j,p))
    for i,j,p in extra:
        if i!=j:candidates.add((i,j,p))
    for i,j,p in candidates:
        z,a,b=direction(B.g[i,p:p+1],B.g[j,p:p+1])
        q=ext(i,B.st[i].metric_row(B.mat,p,a[0],B.W[i]))+ext(j,B.st[j].metric_row(B.mat,p,b[0],B.W[j]))
        add(q,-z[0],-1.)
    raw=csr_matrix(np.array(rows));nr=raw.shape[0];I=eye(n,format='csr')
    mat=vstack([hstack([raw,csr_matrix((nr,n)),csr_matrix(np.array(typ)[:,None])]),
                hstack([I,-I,csr_matrix((n,1))]),hstack([-I,-I,csr_matrix((n,1))])],format='csr')
    q=np.r_[np.zeros(n),np.full(n,.0012),1.]
    sol=linprog(q,A_ub=mat,b_ub=np.r_[lim,np.zeros(2*n)],bounds=[(-trust,trust)]*n+[(0,None)]*(n+1),
                method='highs',options=dict(time_limit=100.))
    if not sol.success:return None,dict(status=sol.message,rows=nr)
    return sol.x[:n].reshape(N,NC),dict(status=sol.message,rows=nr,e=sol.x[-1],l1=sol.x[n:2*n].sum())


def main():
    out=Path('world');out.mkdir(exist_ok=True);base=atlas.Family(Path('previous'))
    C=np.zeros((N,NC));ts=np.linspace(0,1,17);ht=np.linspace(0,1,33)
    mat=atlas.grid(23,29,.19);geo=atlas.grid(49,57,.31)
    hmat=atlas.grid(29,37,.27);hgeo=atlas.grid(69,81,.33)
    A=Batch(base,C,ts,mat,geo,True);H=Batch(base,C,ht,hmat,hgeo)
    rec=dict(initial=H.info,accepted=[],controls=C.tolist(),area_target=base.target,baseline_is_the_full_registered_family=True)
    dst=out/'all-three-cartesian-components-full-material-torus-metric.json'
    save=lambda:dst.write_text(json.dumps(rec,indent=1))
    save();print('direct complete Cartesian baseline',H.info,flush=True)
    # Independent physical derivative includes the global area-normalizing scale.
    i=7;j=3;p=48;t=ts[i];z=np.sin(np.arange(NC)+.34);z/=np.sqrt(np.mean(z*z))
    el,v,_=direction(A.g[i,p:p+1],A.g[j,p:p+1])
    pred=A.st[i].metric_row(mat,p,v[0],A.W[i])@z;pair=[]
    for h in (4e-5,1e-5):
        refs=[]
        for sg in (1,-1):
            o=atlas.State(base,t,sg*h*z);_,g=o.metric(mat)
            refs.append(direction(g[p:p+1],A.g[j,p:p+1])[0][0])
        est=(refs[0]-refs[1])/(2*h);pair.append([h,pred,est,abs(pred-est)])
    rec['FD']=pair;save();print('direct fixed material metric true world derivatives',pair,flush=True)
    if min(u[-1] for u in pair)>1.5e-5:raise ArithmeticError('complete material derivative')
    extra=[];trust=.024
    for it in range(8):
        d,model=propose(A,trust,extra);print('full Cartesian active-set proposal',it,model,flush=True)
        if d is None:break
        ok=False;contact=None;attempt=[]
        for a in (1.,.5,.25,.125,.0625,.03125):
            cc=C+a*d
            try:
                w=Batch(base,cc,ts,mat,geo)
                if w.info['focal']>1 or w.info['ball']<-2e-7 or min(w.info['macro'])<.303:
                    attempt.append([a,'working geometry',w.info['focal'],w.info['ball'],min(w.info['macro'])]);continue
                hh=Batch(base,cc,ht,hmat,hgeo);g=hh.info
            except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
            if g['focal']>.995 or g['ball']<-1e-7 or min(g['macro'])<.3015 or g['D1']-g['D0']<.075:
                attempt.append([a,'held geometry',g['focal'],g['ball'],min(g['macro'])]);contact=hh;continue
            if g['pair']>=H.info['pair']-2e-5 or g['mean']>H.info['mean']+.007:
                attempt.append([a,'held complete metric',g['pair'],g['mean']]);contact=hh;continue
            C=cc;H=hh;rec['controls']=C.tolist();rec['accepted'].append(dict(factor=a,model=model,held=g,previous_attempts=attempt));save()
            A=Batch(base,C,ts,mat,geo,True);ok=True;print('accepted full Cartesian actual-metric correction',it,a,g,flush=True);break
        if not ok:
            rec.setdefault('failed',[]).append(dict(step=it,model=model,attempts=attempt));save()
            if trust<.006:break
            trust*=.5
            if contact is not None:
                t1,t2,point=contact.info['worst'];v=mat.y-np.array(point);v-=np.round(v)
                extra.append((int(np.argmin(abs(ts-t1))),int(np.argmin(abs(ts-t2))),int(np.argmin((v*v).sum(1)))))
    finalts=np.linspace(0,1,65);mat=atlas.grid(43,51,.29);geom=atlas.grid(89,103,.219)
    final=Batch(base,C,finalts,mat,geom);rec['final']=final.info
    p=[]
    for o,w in zip(final.st,final.W):
        tan=w[:,1:3].reshape(*mat.shape,2,3);H0=harm_world.Periods(tan).H;det=np.sqrt(np.linalg.det(H0))
        p.append([np.log(H0[0,0]/det),H0[0,1]/det])
    rec['final_period_ranges']=np.ptp(p,axis=0).tolist();save()
    np.savez_compressed(out/'direct-cartesian-65-time-true-material-metric.npz',metric=final.g,
                        material=mat.y,time=finalts,controls=C,control_time=np.linspace(0,1,N))
    print('independent direct all-component closed shape',final.info,rec['final_period_ranges'],flush=True)


if __name__=='__main__':
    main()
