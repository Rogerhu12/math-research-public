"""Active eigenvalues of the actual inverse-harmonic world metric, with two genuine material-translation controls."""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,eye,vstack,hstack

import graph
import solve as initial
import fullpull
import mass
from signed import direction
from sections import signed_witness

N=9
NC=len(graph.LABELS)
K=NC+2
MAX=NC+2
TAU=2*np.pi


def hats(t):return np.maximum(0,1-(N-1)*abs(t-np.arange(N)/(N-1)))


class World:
    def __init__(self,base,original,Z,times,points,periodres,geometry,loads=False):
        self.z=Z;self.ps=points;self.g=[];self.m=[];self.k=[];self.p=[];self.s=[];self.chart=[]
        self.times=np.array(times);self.v=[];self.D=[]
        for i,t in enumerate(self.times):
            v=hats(t)@Z;S=graph.Surface(base.seed(float(t)),original(t)+v[:NC],base.area,periodres)
            M=fullpull.Material(S,points+t*initial.SHIFT+v[NC:])
            a=S.geom(*geometry,.193,None if i==0 else r,loads)
            if loads:info,dk=a;self.k.append(dk)
            else:info=a
            if i==0:r=info['D']/10
            self.m.append(M);self.s.append(S);self.g.append(M.packed);self.D.append(info)
            self.p.append(S.periods())
        self.g=np.array(self.g)
        ends=[self.m[0].w[:,0],self.m[-1].w[:,0]]
        self.wits=[signed_witness(*ends,k) for k in (1,-1)]
        self.worst=[]
        for i,g in enumerate(self.g):
            for j,h in enumerate(self.g[:i]):
                e,_,_=direction(g,h);idx=int(np.argmax(e))
                self.worst.append((float(e[idx]),i,j,idx))
        self.worst.sort(reverse=True)
        self.info=dict(pair=self.worst[0][0],worst=list(self.worst[0]),D0=self.D[0]['D'],D1=self.D[-1]['D'],
                       period_range=np.ptp([w[0] for w in self.p],axis=0).tolist(),
                       macro=[w['lower']/self.D[0]['D'] for w in self.wits],
                       ball=min(v['ball'] for v in self.D),focal=max(v['focal'] for v in self.D),
                       area_quadrature=max(abs(v['area_check']) for v in self.D),
                       inverse_error=max(q.error for q in self.m),min_chart_jac=min(np.linalg.det(q.J).min() for q in self.m))


def test_gradient(model,C,Z,ts,mat):
    i=4;t=ts[i];seed=model.seed(float(t));control=C(t)+Z[i,:NC];shift=initial.SHIFT*t+Z[i,NC:]
    ids=[3,11,37];vec=np.sin(np.arange(NC)+1.);vec/=np.linalg.norm(vec);ss=np.array([.027,-.019])
    P=np.array([[.2,.1,-.3],[-.12,.08,.22],[.3,-.17,.12]])
    F=np.array([[.03,.08,-.1],[.09,-.07,.21],[.04,.12,.05]])
    def value(e):
        S=graph.Surface(seed,control+e*vec,model.area,(39,47))
        return fullpull.Material(S,mat[ids]+shift+e*ss)
    x=value(0);g,k=x.reverse([0,1,2],P,F);ana=float(g@vec+k@ss)
    out=[]
    for h in (1e-4,3e-5):
        a,b=value(h),value(-h);fd=(np.sum(P*(a.packed-b.packed))+np.sum(F*(a.w[:,0]-b.w[:,0])))/(2*h)
        out.append([h,fd,ana,abs(fd-ana)])
    return out


def propose(st,trust,oldcontacts):
    n=N*K;nr=2*n+2
    rows=[];ub=[]
    def ext(i,z):
        out=np.zeros((N,K))
        out+=hats(st.times[i])[:,None]*z[None,:]
        return out.ravel()
    def row(z,b,e=0,h=0):
        rows.append(np.r_[z,np.zeros(n),e,h]);ub.append(float(b))
    def local(d,s=(0.,0.)):return np.r_[d,s]
    d0=st.info['D0'];r=d0/10
    D0=ext(0,local(st.k[0][2]));DD=ext(len(st.m)-1,local(st.k[-1][2]))
    row(D0-DD,st.info['D1']-d0-.095)
    for i,v in enumerate(st.k):
        k,ds,dd=v
        for j in range(len(k)):row(r*ext(i,local(ds[j]))+.1*k[j]*D0,.992-r*k[j])
    # Separate the most expensive spatial octants, plus recent true active contacts.
    candidate=[]
    for top,i,j,site in st.worst:
        val,a,b=direction(st.g[i],st.g[j])
        sectors={}
        for p in np.argpartition(-val, min(16,len(val)-1))[:16]:
            part=tuple(np.floor(6*(st.ps[p]%1)).astype(int))
            if part not in sectors or val[p]>sectors[part][0]:sectors[part]=(val[p],int(p))
        for e,q in sectors.values():candidate.append((float(e),i,j,q))
    candidate.sort(reverse=True);active=[];seen=set();counts={}
    for item in candidate:
        _,i,j,p=item
        if (i,j,p) in seen or counts.get((i,j),0)>=4:continue
        active.append((i,j,p));seen.add((i,j,p));counts[i,j]=counts.get((i,j),0)+1
        if len(active)>=72:break
    for a in st.worst[:15]:
        _,i,j,p=a
        if (i,j,p) not in seen:seen.add((i,j,p));active.append((i,j,p))
    for i,j,p in oldcontacts:
        if (i,j,p) not in seen and p<len(st.ps):seen.add((i,j,p));active.append((i,j,p))
    for i,j,q in active:
        g,h=st.g[i,q:q+1],st.g[j,q:q+1];l,v,w=direction(g,h)
        da,sa=st.m[i].reverse([q],v);db,sb=st.m[j].reverse([q],w)
        row(ext(i,local(da,sa))+ext(j,local(db,sb)),-l[0],e=-1)
    # The same support labels stay fixed in these two branch derivatives.
    x=st.m[0].w[:,0];y=st.m[-1].w[:,0]
    for w in st.wits:
        ids=np.array(w['labels']);wt=np.array(w['weights']);wt/=wt.sum();R=np.array(w['T']);t=np.array(w['translation'])
        residual=x[ids]@R+t-y[ids];v=wt[:,None]*residual/w['lower']
        da,sa=st.m[0].reverse(ids,position=v@R.T)
        db,sb=st.m[-1].reverse(ids,position=-v)
        row(.305*D0-ext(0,local(da,sa))-ext(len(st.m)-1,local(db,sb)),w['lower']-.305*d0)
    pp=np.array([a[0] for a in st.p]);mid=(pp.max(0)+pp.min(0))/2
    for i,(val,A) in enumerate(st.p):
        for j in (0,1):
            q=ext(i,local(A[j]))
            for sg in (1,-1):row(sg*q,-sg*(val[j]-mid[j]),h=-1)
    v=csr_matrix(rows);I=eye(n,format='csr');zero=csr_matrix((n,2))
    inequalities=vstack([v,hstack([I,-I,zero]),hstack([-I,-I,zero])],format='csr')
    b=np.r_[ub,np.zeros(2*n)];bounds=[]
    for i in range(N):
        bounds += [(-trust,trust)]*NC+([(0,0)]*2 if i==0 else [(-.018,.018)]*2)
    obj=np.r_[np.zeros(n),np.full(n,.0007),1.,3.]
    sol=linprog(obj,A_ub=inequalities,b_ub=b,bounds=bounds+[(0,None)]*n+[(0,None)]*2,method='highs')
    if not sol.success:return None,dict(status=sol.message),active
    return sol.x[:n].reshape(N,K),dict(status=sol.message,active_pairs=len(active),e=sol.x[-2],period_half=sol.x[-1],l1=sol.x[n:2*n].sum()),active


def main():
    src=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    prior=np.load(src/'whole-physical-normal-graph-metrics-and-same-harmonic-atlas.npz')
    base=initial.Family(src);C=PchipInterpolator(prior['control_time'],prior['controls'],axis=0)
    Z=np.zeros((N,K));ts=np.linspace(0,1,17);ht=np.linspace(0,1,33)
    pts=mass.grid(21,25,.201).reshape(-1,2)/TAU
    fine=mass.grid(29,37,.263).reshape(-1,2)/TAU
    fd=test_gradient(base,C,Z,np.linspace(0,1,N),pts)
    rep=dict(derivative=fd,accepted=[],controls=Z.tolist(),labels=graph.LABELS)
    dest=out/'true-complete-inverse-harmonic-eigenvalue-control.json'
    save=lambda:dest.write_text(json.dumps(rep,indent=1))
    save();print('independent complete inverse material world and translation load tests',fd,flush=True)
    if min(x[-1] for x in fd)>3e-6:raise ArithmeticError('unsmoothed true physical pullback')
    st=World(base,C,Z,ts,pts,(39,47),(49,57),True)
    held=World(base,C,Z,ht,fine,(49,57),(69,79));report=held.info
    rep['initial']=report;save();print('initial actual complete eigenvalue objective',report,flush=True)
    old=[];extra=[]
    for k in range(6):
        d,model,active=propose(st,.17,old);print('full unsmoothed true active direction',k,model,flush=True)
        if d is None:break
        accepted=False;newcontact=None
        for fac in (1.,.5,.25,.125,.0625,.03125):
            zz=Z+fac*d
            try:
                w=World(base,C,zz,ts,pts,(39,47),(49,57))
                if w.info['focal']>1 or w.info['ball']<-4e-8 or min(w.info['macro'])<.303:continue
                q=World(base,C,zz,ht,fine,(49,57),(69,79));s=q.info
            except (ArithmeticError,np.linalg.LinAlgError,ValueError):continue
            if s['focal']>.994 or s['ball']<-5e-8 or min(s['macro'])<.303 or s['D1']-s['D0']<.080:continue
            if s['pair']>=report['pair']-2e-5 or max(s['period_range'])>max(.012,1.2*max(report['period_range'])):
                if newcontact is None:newcontact=s['worst'];continue
                continue
            Z=zz;report=s;held=q;accepted=True;rep['accepted'].append(dict(factor=fac,model=model,result=s));rep['controls']=Z.tolist();save()
            print('accepted whole physical and registered metric eigenvalue step',k,fac,s,flush=True);break
        if accepted:
            old=active[:16];st=World(base,C,Z,ts,pts,(39,47),(49,57),True);continue
        if newcontact is None:break
        _,i,j,p=newcontact
        tag=tuple(np.round(fine[p],12))
        if tag in extra:break
        extra.append(tag);pts=np.vstack([pts,fine[p]])
        a=int(np.argmin(abs(ts-ht[i])));b=int(np.argmin(abs(ts-ht[j])))
        old=active[:12]+([(a,b,len(pts)-1)] if a!=b else [])
        st=World(base,C,Z,ts,pts,(39,47),(49,57),True)
    endtimes=np.linspace(0,1,65);mat=mass.grid(33,43,.379).reshape(-1,2)/TAU
    last=World(base,C,Z,endtimes,mat,(57,65),(91,103));rep['final']=last.info;save()
    np.savez_compressed(out/'complete-65-time-normal-graph-actual-marked-tensors.npz',metric=last.g,
                        corrections=Z,correction_time=np.linspace(0,1,N),material=mat,time=endtimes)
    print('65 true complete unsmoothed material times',last.info,flush=True)


if __name__=='__main__':
    main()
