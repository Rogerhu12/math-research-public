"""Use exact affine Cartesian increments, true material tensors and both finite focal pencils on the eight-step closed torus."""
import json
from pathlib import Path
import numpy as np
import osqp
from scipy.sparse import csc_matrix,csr_matrix,diags,eye,hstack,kron,vstack,triu
import atlas
import direct
import active
import mass
from signed import direction
from finite_reserve import FiniteFocalReserve

N=9
NC=atlas.NC
R=.2675
OLD=atlas.State

class Frozen:
    def __init__(self,src):
        self.f=atlas.Family(src);self.target=self.f.target
        self.c=np.load(src/'direct-cartesian-65-time-true-material-metric.npz')['controls']
        self.st={};self.cache={}
    def base(self,t,g):
        if t not in self.st:self.st[t]=OLD(self.f,t,active.hats(t)@self.c)
        key=(t,id(g))
        if key not in self.cache:self.cache[key]=self.st[t].jets(g)
        return self.cache[key]

class Affine(OLD):
    def __init__(self,f,t,c):
        self.family=f;self.t=t;self.c=c;self.scale=1.;self.dlogscale=np.zeros(NC)
    def load(self,g,ids,L,W):
        raw=np.zeros((atlas.NU*atlas.NV,3));ids=np.asarray(ids,int)
        for j in range(6):
            if np.any(L[:,j]):raw+=g.b[j][ids].T@L[:,j]
        return raw.ravel()

def ext(t,x):
    return (active.hats(t)[:,None]*x.reshape(1,NC)).ravel()

def spatial_regularizer():
    nu,nv=atlas.NU,atlas.NV
    def lap(k):
        I=np.eye(k);return csr_matrix(2*I-np.roll(I,1,axis=0)-np.roll(I,-1,axis=0))
    L=kron(lap(nu),eye(nv))+kron(eye(nu),lap(nv))
    temporal=diags([-np.ones(N-1),np.ones(N-1)],[0,1],shape=(N-1,N))
    return (.032*eye(N*NC)+.014*kron(eye(N),kron(L.T@L,eye(3)))
            +.014*kron(temporal.T@temporal,eye(NC))).tocsc()

def full_tensor_energy(B):
    G=B.g[:,:,[0,1,1,2]].reshape(len(B.ts),len(B.mat.y),2,2)
    v,V=np.linalg.eigh(G.mean(0))
    Q=(V/np.sqrt(v[:,None,:]))@V.swapaxes(1,2)
    w=Q[None]@G@Q[None];npt=len(Q);nt=len(B.ts)
    b0=[B.mat.b[1].multiply(Q[:,a,0,None])+B.mat.b[2].multiply(Q[:,a,1,None]) for a in (0,1)]
    perm=np.arange(NC).reshape(3,NC//3).T.ravel()
    Jmean=csr_matrix((3*npt,N*NC));M=csr_matrix((N*NC,N*NC));q=np.zeros(N*NC);sy=np.zeros(3*npt);second=0.
    for i,t in enumerate(B.ts):
        T=Q@B.W[i][:,1:3];rr=[];yy=[]
        for a,b,scale in [(0,0,1.),(0,1,np.sqrt(2)),(1,1,1.)]:
            k=hstack([b0[a].multiply(T[:,b,d,None])+b0[b].multiply(T[:,a,d,None]) for d in range(3)],format='csr')
            rr.append(scale*k[:,perm]);yy.append(scale*w[i,:,a,b])
        local=vstack(rr,format='csr');time=csr_matrix(active.hats(t)[None,:]);J=kron(time,local,format='csr')
        y=np.concatenate(yy);Jmean+=J/nt;M+=J.T@J/nt;q+=J.T@y/nt;sy+=y/nt;second+=y@y/nt
    M=(M-Jmean.T@Jmean)/npt;q=(q-Jmean.T@sy)/npt
    E=float((second-sy@sy)/npt)
    # Directly check the frozen-whitening variance derivative of every true material tangent.
    if not getattr(full_tensor_energy,'checked',False):
        z=np.sin(np.arange(N*NC)*.039+np.arange(N*NC)%5).reshape(N,NC);directional=2*q@z.ravel()
        de=[]
        for t in B.ts:de.append(B.mat.change(active.hats(t)@z)[:,1:3])
        de=np.asarray(de);T=np.stack([w[:,1:3] for w in B.W]);cost=[]
        for sig in (-1,1):
            Wt=Q[None]@(T+sig*1.e-6*de);C=Wt@Wt.swapaxes(-1,-2);C-=C.mean(0)
            cost.append(np.sum(C**2)/(nt*npt))
        fd=(cost[1]-cost[0])/(2e-6);print('all-material fixed-whitening variance FD',directional,fd,abs(fd-directional),flush=True)
        if abs(fd-directional)>2e-5:raise ArithmeticError('complete covariance derivative')
        full_tensor_energy.checked=True
    return M,q,E

class Frame:
    def __init__(self,st,g,t):
        self.t=t;self.st=st;self.g=g;W=st.jets(g);self.W=W
        T=W[:,1:3];N0=np.cross(T[:,0],T[:,1]);N0/=np.linalg.norm(N0,axis=1)[:,None]
        Gi=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        B=np.einsum('nac,nc->na',W[:,3:],N0)[:,[0,1,1,2]].reshape(-1,2,2)
        k=np.max(abs(np.linalg.eigvalsh(Gi@B@Gi.swapaxes(1,2))),axis=1)
        sector=(np.floor(g.y[:,0]*4).astype(int)*4+np.floor(g.y[:,1]*4).astype(int))
        ids=set(np.argsort(k)[-6:].tolist())
        for j in range(16):
            rr=np.flatnonzero(sector==j)
            if len(rr):
                m=rr[np.argmax(k[rr])]
                if R*k[m]>.91:ids.add(int(m))
        self.ids=np.array(sorted(ids));self.m=FiniteFocalReserve(W[self.ids],R,R,tangent_norm_bound=.22,gamma=30,gamma_radius=1.e6)
        eye18=np.eye(18).reshape(18,6,3);v=[]
        for a in eye18:v.append(self.m.linear_fields(np.broadcast_to(a,(len(self.ids),6,3)),0.))
        self.J=np.stack([s['linear_pencil_increment'] for s in v],axis=-1)
        self.K=np.stack([s['convex_quadratic_coordinates'] for s in v],axis=-1)
        self.A=np.stack([s['A'] for s in v],axis=-1)
    def cuts(self,C,tol=8.e-5):
        dl=(active.hats(self.t)@C).reshape(-1,3)
        d=np.stack([b[self.ids]@dl for b in self.g.b],axis=1).reshape(len(self.ids),18)
        p=self.m.base+np.einsum('nsabk,nk->nsab',self.J,d);u=np.einsum('ndk,nk->nd',self.K,d)
        eta=(u*u).sum(1);ev,V=np.linalg.eigh(p);small=ev[:,:,0]-eta[:,None]
        A=np.einsum('nabk,nk->nab',self.A,d);an=np.linalg.norm(A.reshape(-1,4),axis=1)
        out=[]
        for i,sign in zip(*np.where(small<tol)):
            v=V[i,sign,:,0];g=np.einsum('i,ijk,j->k',v,self.J[i,sign],v)-2*u[i]@self.K[i]
            row=ext(self.t,self.st.load(self.g,[self.ids[i]],g.reshape(1,6,3),self.W))
            out.append((tol-small[i,sign],-row,small[i,sign]-tol-g@d[i]))
        for i in np.flatnonzero(an>.22):
            g=-np.einsum('ij,ijk->k',A[i],self.A[i])/an[i]
            row=ext(self.t,self.st.load(self.g,[self.ids[i]],g.reshape(1,6,3),self.W))
            out.append((an[i]-.22,-row,.22-an[i]-g@d[i]))
        return out,float(small.min()),float(an.max())

def physical_rows(B):
    rows=[];lim=[];typ=[]
    def add(v,b,e=0.):rows.append(v);lim.append(b);typ.append(e)
    D=B.info['D0'];loads=[]
    for i,t in enumerate(B.ts):
        g,B0=B.st[i].geometry(B.geo,R,True);dD,fc,bc=B0;loads.append(dD)
        for value,row,dr in bc:add(-ext(t,row),value-.002)
    add(ext(0.,loads[0]),10*R-D);add(-ext(1.,loads[-1]),B.info['D1']-2.765)
    for w in B.wits:
        I=np.array(w['labels']);wt=np.array(w['weights']);wt/=wt.sum();T=np.array(w['T']);p=np.array(w['translation'])
        x=B.W[0][I,0];y=B.W[-1][I,0];v=wt[:,None]*(x@T+p-y)/w['lower']
        L=np.zeros((len(I),6,3));L[:,0]=v@T.T;a=ext(0.,B.st[0].load(B.mat,I,L,B.W[0]))
        L[:,0]=-v;b=ext(1.,B.st[-1].load(B.mat,I,L,B.W[-1]))
        add(.303*ext(0.,loads[0])-a-b,w['lower']-.303*D)
    tags={(int(i),int(j),p) for p,(i,j) in enumerate(zip(B.high,B.low))}
    for val,i,j,p in sorted(B.perpair,reverse=True)[:100]:tags.add((i,j,p))
    for i,j,p in tags:
        z,a,b=direction(B.g[i,p:p+1],B.g[j,p:p+1])
        row=ext(B.ts[i],B.st[i].metric_row(B.mat,p,a[0],B.W[i]))+ext(B.ts[j],B.st[j].metric_row(B.mat,p,b[0],B.W[j]))
        add(row,-float(z[0]),-1.)
    return rows,lim,typ

def proposal(B,trust,H):
    M,q0,baseE=full_tensor_energy(B);n=N*NC
    PP=csc_matrix(vstack([hstack([2.5*M+spatial_regularizer(),csr_matrix((n,1))]),csr_matrix((1,n+1))]));PP=triu(PP,format='csc')
    q=np.r_[2.5*q0,1.]
    rows,b,ep=physical_rows(B)
    # Retain the actual off-grid locations as distinct material constraints.
    for p0 in np.argsort(H.maxlog)[-54:]:
        i,j=int(H.high[p0]),int(H.low[p0])
        ev,l,r0=direction(H.g[i,p0:p0+1],H.g[j,p0:p0+1])
        row=ext(H.ts[i],H.st[i].metric_row(H.mat,p0,l[0],H.W[i]))+ext(H.ts[j],H.st[j].metric_row(H.mat,p0,r0[0],H.W[j]))
        rows.append(row);b.append(-float(ev[0]));ep.append(-1.)
    frames=[Frame(o,B.geo,t) for o,t in zip(B.st,B.ts)]
    for j in np.argsort([d['focal'] for d in H.d])[-9:]:
        frames.append(Frame(H.st[j],H.geo,H.ts[j]))
    C=np.zeros((N,NC));record=[]
    for it in range(7):
        new=[];mi=1.;ma=0.
        for f in frames:
            c,m,a=f.cuts(C);new.extend(c);mi=min(mi,m);ma=max(ma,a)
        if it and not new:break
        new=sorted(new,key=lambda v:-v[0])[:100]
        for _,z,v in new:rows.append(z);b.append(v);ep.append(0.)
        mat=vstack([hstack([csr_matrix(rows),csr_matrix(np.array(ep)[:,None])]),eye(n+1)],format='csc')
        lo=np.r_[np.full(len(b),-np.inf),np.full(n,-trust),0.]
        hi=np.r_[b,np.full(n,trust),5.]
        qp=osqp.OSQP();qp.setup(P=PP,q=q,A=mat,l=lo,u=hi,verbose=False,
            eps_abs=2.e-5,eps_rel=2.e-5,max_iter=16000,polishing=False,adaptive_rho=True)
        qp.warm_start(x=np.r_[C.ravel(),B.info['pair']]);res=qp.solve()
        record.append([it,res.info.status,int(res.info.iter),len(new),mi,ma])
        if res.x is None or not np.isfinite(res.x).all() or res.info.status_val not in (1,2,7):
            return None,dict(history=record,rms2=baseE)
        C=res.x[:-1].reshape(N,NC)
    return C,dict(history=record,rms2=baseE,active_row_count=len(b),model_peak=float(res.x[-1]),
                  focal_stations=sum(len(f.ids) for f in frames)),frames

def run():
    out=Path('world');out.mkdir(exist_ok=True);f=Frozen(Path('previous'));atlas.State=Affine
    ts=np.linspace(0,1,17);ht=np.linspace(0,1,33)
    mat=atlas.grid(23,29,.193);geom=atlas.grid(49,57,.31)
    hm=atlas.grid(31,39,.289);hg=atlas.grid(69,81,.33)
    C=np.zeros((N,NC));B=direct.Batch(f,C,ts,mat,geom);H=direct.Batch(f,C,ht,hm,hg)
    paper=dict(baseline=H.info,accepted=[],attempts=[],fixed_conservative_radius=R)
    dest=out/'actual-affine-focal-common-tensor-updates.json';save=lambda:dest.write_text(json.dumps(paper,indent=1))
    save();print('affine complete parent',H.info,flush=True)
    trust=.024
    for it in range(7):
        v=proposal(B,trust,H);d,model=v[:2];frames=v[2] if len(v)>2 else []
        print('finite actual cone model',it,model,flush=True)
        if d is None:break
        attempt=[]
        for a in (1.,.75,.5,.25,.125,.0625,.03125):
            inner=min(f0.cuts(a*d)[1] for f0 in frames);tr=max(f0.cuts(a*d)[2] for f0 in frames)
            if inner<0 or tr>.22:attempt.append([a,'finite focal reserve',inner,tr]);continue
            z=C+a*d
            hh=direct.Batch(f,z,ht,hm,hg);g=hh.info
            ok=g['D0']<=10*R and g['D1']>=2.758 and g['focal']*(10*R/g['D0'])<.9985 and g['ball']>=-1e-8 and min(g['macro'])>.302
            if not ok:attempt.append([a,'held geometry',g['focal'],g['ball'],g['D0'],min(g['macro'])]);continue
            if g['pair']>=H.info['pair']-1e-5 or g['mean']>H.info['mean']+.00005:
                attempt.append([a,'held tensors',g['pair'],g['mean']]);continue
            C=z;H=hh;paper['accepted'].append(dict(factor=a,model=model,held=g,finite_min=inner,trust_tangent=tr))
            print('accepted exact-affine complete torus',it,a,g,inner,tr,flush=True)
            B=direct.Batch(f,C,ts,mat,geom);break
        else:
            trust*=.55
        paper['attempts'].append(attempt);paper['controls']=C.tolist();save()
        if trust<.003:break
    end=direct.Batch(f,C,np.linspace(0,1,65),atlas.grid(43,51,.2901),atlas.grid(89,103,.219))
    paper['final']=end.info;save()
    np.savez_compressed(out/'affine-complete-material-torus-65-times.npz',controls=C,time=end.ts,material=end.mat.y,metric=end.g)
    print('65-time independent full field with both finite focal pencils',end.info,flush=True)

if __name__=='__main__':run()
